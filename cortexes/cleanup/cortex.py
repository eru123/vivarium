from __future__ import annotations

import time
from pathlib import Path
from typing import Any

from soma.cortex import Cortex


class CleanupCortex(Cortex):
    name = "cleanup"
    version = "0.0.1"
    description = "Removes temporary files and old logs."
    methods = ["run", "preview"]

    def handle(self, method: str, payload: dict[str, Any]) -> dict[str, Any]:
        if method == "run":
            return self.run(payload)
        if method == "preview":
            return self.preview(payload)
        raise ValueError(f"unknown method: {method}")

    def targets(self, payload: dict[str, Any]) -> list[Path]:
        config = self.config()
        keep_days = int(payload.get("keep_days", config.get("keep_days", 7)))
        cutoff = time.time() - keep_days * 86400
        targets = []
        for path in self.home.rglob("*"):
            if not path.is_file():
                continue
            relative = path.relative_to(self.home)
            if relative.parts and relative.parts[0] not in {"tmp", "logs", "cache"}:
                continue
            try:
                if path.stat().st_mtime < cutoff:
                    targets.append(path)
            except OSError:
                continue
        return targets

    def preview(self, payload: dict[str, Any]) -> dict[str, Any]:
        targets = self.targets(payload)
        return {"targets": [str(path) for path in targets], "count": len(targets)}

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        targets = self.targets(payload)
        removed = []
        for path in targets:
            try:
                path.unlink()
                removed.append(str(path))
            except OSError:
                continue
        return {"removed": removed, "count": len(removed)}
