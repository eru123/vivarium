from __future__ import annotations

import subprocess
import time
from typing import Any

import psutil

from soma.cortex import Cortex


class ProcessCortex(Cortex):
    name = "process"
    version = "0.0.1"
    description = "Lists, starts, and stops processes."
    methods = ["list", "start", "stop", "status"]

    def __init__(self) -> None:
        self.children: dict[int, dict[str, Any]] = {}

    def handle(self, method: str, payload: dict[str, Any]) -> dict[str, Any]:
        if method == "list":
            return self.list_processes(payload)
        if method == "start":
            return self.start(payload)
        if method == "stop":
            return self.stop(payload)
        if method == "status":
            return self.status(payload)
        raise ValueError(f"unknown method: {method}")

    def list_processes(self, payload: dict[str, Any]) -> dict[str, Any]:
        limit = int(payload.get("limit", 100))
        rows = []
        for proc in psutil.process_iter(["pid", "name", "username", "cpu_percent", "memory_percent"]):
            try:
                rows.append(
                    {
                        "pid": proc.info["pid"],
                        "name": proc.info["name"],
                        "username": proc.info["username"],
                        "cpu_percent": proc.info["cpu_percent"] or 0.0,
                        "memory_percent": round(proc.info["memory_percent"] or 0.0, 2),
                    }
                )
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue
        rows.sort(key=lambda row: row["memory_percent"], reverse=True)
        return {"processes": rows[:limit], "count": len(rows)}

    def start(self, payload: dict[str, Any]) -> dict[str, Any]:
        cmd = payload["cmd"]
        args = payload.get("args", [])
        cwd = payload.get("cwd")
        process = subprocess.Popen(
            [cmd, *args],
            cwd=cwd,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            start_new_session=True,
        )
        self.children[process.pid] = {"cmd": cmd, "args": args, "started": time.time()}
        return {"pid": process.pid, "cmd": cmd, "args": args}

    def stop(self, payload: dict[str, Any]) -> dict[str, Any]:
        if not payload.get("confirm"):
            raise PermissionError("stop requires confirm: true")
        pid = int(payload["pid"])
        try:
            process = psutil.Process(pid)
            process.terminate()
            process.wait(timeout=10)
        except psutil.NoSuchProcess:
            return {"pid": pid, "stopped": False, "reason": "not found"}
        self.children.pop(pid, None)
        return {"pid": pid, "stopped": True}

    def status(self, payload: dict[str, Any]) -> dict[str, Any]:
        pid = int(payload["pid"])
        try:
            process = psutil.Process(pid)
            return {"pid": pid, "running": process.is_running(), "name": process.name()}
        except psutil.NoSuchProcess:
            return {"pid": pid, "running": False}
