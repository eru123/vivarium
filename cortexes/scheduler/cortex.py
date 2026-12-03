from __future__ import annotations

import threading
import time
from datetime import datetime, timezone
from typing import Any

from soma.cortex import Cortex


class SchedulerCortex(Cortex):
    name = "scheduler"
    version = "0.0.1"
    description = "Runs cortex methods on an interval."
    methods = ["add", "list", "remove", "run"]

    def setup(self, context: dict[str, Any]) -> None:
        super().setup(context)
        self._lock = threading.Lock()
        self._stop = threading.Event()
        self.jobs: dict[str, dict[str, Any]] = self.load_json("scheduler.json", {})
        self._thread = threading.Thread(target=self._loop, daemon=True)
        self._thread.start()

    def _save(self) -> None:
        self.save_json("scheduler.json", self.jobs)

    def has_work(self) -> bool:
        with self._lock:
            return len(self.jobs) > 0

    def _loop(self) -> None:
        while not self._stop.is_set():
            time.sleep(1)
            now = time.time()
            with self._lock:
                due = [name for name, job in self.jobs.items() if job.get("next_run", 0) <= now]
            for name in due:
                self._run_job(name)

    def _run_job(self, name: str) -> None:
        with self._lock:
            job = self.jobs.get(name)
            if not job:
                return
            job["last_run"] = datetime.now(timezone.utc).isoformat()
            job["next_run"] = time.time() + float(job.get("interval_s", 60))
        try:
            result = self.invoke(job["method"], job.get("payload", {}))
            with self._lock:
                job["last_status"] = "ok"
                job["last_error"] = None
                job["last_result"] = result
        except Exception as exc:
            with self._lock:
                job["last_status"] = "error"
                job["last_error"] = str(exc)
        self._save()

    def handle(self, method: str, payload: dict[str, Any]) -> dict[str, Any]:
        if method == "add":
            return self.add(payload)
        if method == "list":
            return self.list_jobs()
        if method == "remove":
            return self.remove(payload)
        if method == "run":
            return self.run(payload)
        raise ValueError(f"unknown method: {method}")

    def add(self, payload: dict[str, Any]) -> dict[str, Any]:
        name = payload["name"]
        method = payload["method"]
        interval_s = float(payload.get("interval_s", 60))
        with self._lock:
            self.jobs[name] = {
                "name": name,
                "method": method,
                "payload": payload.get("payload", {}),
                "interval_s": interval_s,
                "next_run": time.time() + interval_s,
                "last_run": None,
                "last_status": None,
                "last_error": None,
            }
            self._save()
            return {"job": dict(self.jobs[name])}

    def list_jobs(self) -> dict[str, Any]:
        with self._lock:
            return {"jobs": [dict(job) for job in self.jobs.values()]}

    def remove(self, payload: dict[str, Any]) -> dict[str, Any]:
        name = payload["name"]
        with self._lock:
            removed = self.jobs.pop(name, None) is not None
            self._save()
        return {"name": name, "removed": removed}

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        name = payload["name"]
        with self._lock:
            job = self.jobs.get(name)
            if not job:
                raise ValueError(f"unknown job: {name}")
        threading.Thread(target=self._run_job, args=(name,), daemon=True).start()
        return {"name": name, "started": True}
