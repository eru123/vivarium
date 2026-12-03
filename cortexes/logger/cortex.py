from __future__ import annotations

import re
import shutil
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from soma.cortex import Cortex


class LoggerCortex(Cortex):
    name = "logger"
    version = "0.0.1"
    description = "Tails, searches, and rotates the soma logs."
    methods = ["tail", "search", "rotate"]

    def handle(self, method: str, payload: dict[str, Any]) -> dict[str, Any]:
        if method == "tail":
            return self.tail(payload)
        if method == "search":
            return self.search(payload)
        if method == "rotate":
            return self.rotate(payload)
        raise ValueError(f"unknown method: {method}")

    def log_path(self, payload: dict[str, Any]) -> Path:
        name = payload.get("file", "soma.log")
        path = (self.logs_dir / name).resolve()
        logs_root = self.logs_dir.resolve()
        if logs_root not in path.parents and path != logs_root:
            raise PermissionError(f"log file is outside the logs directory: {path}")
        return path

    def tail(self, payload: dict[str, Any]) -> dict[str, Any]:
        path = self.log_path(payload)
        lines = int(payload.get("lines", 100))
        if not path.exists():
            return {"file": str(path), "lines": []}
        content = path.read_text(encoding="utf-8", errors="replace").splitlines()
        return {"file": str(path), "lines": content[-lines:]}

    def search(self, payload: dict[str, Any]) -> dict[str, Any]:
        path = self.log_path(payload)
        pattern = payload["pattern"]
        limit = int(payload.get("limit", 100))
        if not path.exists():
            return {"file": str(path), "matches": []}
        regex = re.compile(pattern)
        matches = []
        with path.open("r", encoding="utf-8", errors="replace") as handle:
            for line_number, line in enumerate(handle, start=1):
                if regex.search(line):
                    matches.append({"line": line_number, "text": line.rstrip("\n")})
                    if len(matches) >= limit:
                        break
        return {"file": str(path), "matches": matches}

    def rotate(self, payload: dict[str, Any]) -> dict[str, Any]:
        path = self.log_path(payload)
        if not path.exists():
            return {"file": str(path), "rotated": False}
        timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        archive = path.with_name(f"{path.name}.{timestamp}")
        shutil.copy2(path, archive)
        return {"file": str(path), "archive": str(archive), "rotated": True}
