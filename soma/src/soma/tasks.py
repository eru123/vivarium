from __future__ import annotations

import threading
import time
import uuid
from dataclasses import dataclass


@dataclass
class Task:
    id: str
    name: str
    started_at: float
    duration_ms: int


class TaskTracker:
    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._tasks: dict[str, Task] = {}

    def start(self, name: str, duration_ms: int) -> str:
        task_id = uuid.uuid4().hex
        task = Task(task_id, name, time.time(), duration_ms)
        with self._lock:
            self._tasks[task_id] = task
        return task_id

    def complete(self, task_id: str) -> None:
        with self._lock:
            self._tasks.pop(task_id, None)

    def count(self) -> int:
        with self._lock:
            return len(self._tasks)

    def active(self) -> list[dict]:
        with self._lock:
            return [
                {"id": task.id, "name": task.name, "duration_ms": task.duration_ms}
                for task in self._tasks.values()
            ]
