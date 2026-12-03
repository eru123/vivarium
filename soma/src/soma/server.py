from __future__ import annotations

import logging
import os
import threading
import time

from . import config, protocol, tasks
from .cortex_manager import CortexManager
from .git_home import checkpoint
from .transport import create_server

logger = logging.getLogger("soma")


class Soma:
    def __init__(self) -> None:
        self.started_at = time.time()
        self.connections = 0
        self.tasks = tasks.TaskTracker()
        self.has_seen_connection = False
        self.stop_event = threading.Event()
        self._lock = threading.Lock()
        self._server = None
        self.cortex_manager = CortexManager(config.soma_home() / "cortexes")

    def status(self) -> dict:
        return {
            "running": True,
            "version": config.VERSION,
            "pid": os.getpid(),
            "connections": self.connections,
            "tasks": self.tasks.count(),
            "uptime_s": round(time.time() - self.started_at, 3),
            "data_home": str(config.soma_home()),
            "cortexes": len(self.cortex_manager.cortexes),
            "has_work": self.cortex_manager.has_work() or self.tasks.count() > 0,
        }

    def handle(self, conn) -> None:
        with self._lock:
            self.connections += 1
            self.has_seen_connection = True
        logger.info("client connected; connections=%d", self.connections)
        try:
            while not self.stop_event.is_set():
                line = conn.recv_line()
                if not line:
                    break
                try:
                    message = protocol.decode(line)
                except Exception as exc:
                    conn.send(protocol.encode(protocol.response("", False, error=f"invalid json: {exc}")))
                    continue
                self.dispatch(conn, message)
        except Exception:
            logger.exception("client handler error")
        finally:
            with self._lock:
                self.connections -= 1
            try:
                conn.close()
            except Exception:
                pass
            logger.info("client disconnected; connections=%d", self.connections)

    def dispatch(self, conn, message: dict) -> None:
        message_type = message.get("type")
        if message_type == "request":
            method = message.get("method")
            payload = message.get("payload") or {}
            request_id = message.get("id", "")
            try:
                result = self.call(method, payload)
                conn.send(protocol.encode(protocol.response(request_id, True, result)))
            except Exception as exc:
                conn.send(protocol.encode(protocol.response(request_id, False, error=str(exc))))
            if method == "stop":
                if self._server is not None:
                    self._server.close()
        elif message_type == "notification":
            if message.get("method") == "disconnect":
                conn.close()

    def call(self, method: str, payload: dict) -> dict:
        if method == "wake":
            return {"ok": True, "pid": os.getpid(), "version": config.VERSION}
        if method == "discover":
            return {
                "methods": ["wake", "discover", "ping", "status", "echo", "task", "stop", "cortex.list", "cortex.status"],
                "cortexes": self.cortex_manager.list(),
                "version": config.VERSION,
                "pid": os.getpid(),
            }
        if method == "cortex.list":
            return {"cortexes": self.cortex_manager.list()}
        if method == "cortex.status":
            return {"cortexes": self.cortex_manager.status()}
        if method in self.cortex_manager.methods:
            return self.cortex_manager.invoke(method, payload)
        if method == "ping":
            return {"pong": True, "version": config.VERSION, "pid": os.getpid()}
        if method == "status":
            return self.status()
        if method == "echo":
            return payload
        if method == "task":
            duration_ms = int(payload.get("duration_ms", 1000))
            task_id = self.tasks.start(payload.get("name", "task"), duration_ms)
            timer = threading.Timer(duration_ms / 1000, self.tasks.complete, args=(task_id,))
            timer.daemon = True
            timer.start()
            return {"task_id": task_id, "duration_ms": duration_ms}
        if method == "stop":
            self.stop_event.set()
            return {"ok": True}
        raise ValueError(f"unknown method: {method}")

    def homeostat(self) -> None:
        while not self.stop_event.is_set():
            time.sleep(1)
            with self._lock:
                no_connections = self.connections == 0
                no_tasks = self.tasks.count() == 0 and not self.cortex_manager.has_work()
                seen = self.has_seen_connection
            if no_connections and no_tasks and seen:
                logger.info("no connections and no tasks; exiting")
                self.stop_event.set()
                if self._server is not None:
                    self._server.close()
                return

    def serve(self) -> None:
        home = config.soma_home()
        home.mkdir(parents=True, exist_ok=True)
        config.logs_dir().mkdir(parents=True, exist_ok=True)
        config.data_dir().mkdir(parents=True, exist_ok=True)
        config.config_dir().mkdir(parents=True, exist_ok=True)

        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s %(levelname)s %(message)s",
            handlers=[
                logging.FileHandler(config.log_file(), encoding="utf-8"),
                logging.StreamHandler(),
            ],
        )

        self._server = create_server(config.socket_path())
        logger.info("soma %s listening on %s", config.VERSION, config.socket_path())

        context = {
            "home": home,
            "data_dir": config.data_dir(),
            "config_dir": config.config_dir(),
            "logs_dir": config.logs_dir(),
            "logger": logger,
            "invoke": self.cortex_manager.invoke,
        }
        self.cortex_manager.load_all(context)
        logger.info("loaded %d cortexes", len(self.cortex_manager.cortexes))

        homeostat = threading.Thread(target=self.homeostat, daemon=True)
        homeostat.start()

        try:
            while not self.stop_event.is_set():
                try:
                    conn = self._server.accept()
                except Exception:
                    if self.stop_event.is_set():
                        break
                    raise
                threading.Thread(target=self.handle, args=(conn,), daemon=True).start()
        finally:
            try:
                self._server.close()
            except Exception:
                pass
            checkpoint(home, "chore: soma checkpoint")
            logger.info("soma exited")
