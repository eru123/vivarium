from __future__ import annotations

import re
from pathlib import Path
from typing import Any

from soma.cortex import Cortex


class SearchCortex(Cortex):
    name = "search"
    version = "0.0.1"
    description = "Searches files and text inside the allowed roots."
    methods = ["files", "text"]

    def roots(self) -> list[Path]:
        roots = self.config().get("allowed_roots", [])
        paths = [Path(root).resolve() for root in roots]
        paths.append(self.home.resolve())
        return paths

    def resolve(self, path_value: str) -> Path:
        path = Path(path_value).expanduser()
        if not path.is_absolute():
            path = self.home / path
        path = path.resolve()
        for root in self.roots():
            if path == root or root in path.parents:
                return path
        raise PermissionError(f"path is outside the allowed roots: {path}")

    def handle(self, method: str, payload: dict[str, Any]) -> dict[str, Any]:
        if method == "files":
            return self.files(payload)
        if method == "text":
            return self.text(payload)
        raise ValueError(f"unknown method: {method}")

    def files(self, payload: dict[str, Any]) -> dict[str, Any]:
        root = self.resolve(payload.get("root", str(self.home)))
        pattern = payload.get("pattern", "*")
        limit = int(payload.get("limit", 100))
        matches = []
        for path in root.rglob(pattern):
            if path.is_file():
                matches.append(str(path))
                if len(matches) >= limit:
                    break
        return {"root": str(root), "files": matches}

    def text(self, payload: dict[str, Any]) -> dict[str, Any]:
        root = self.resolve(payload.get("root", str(self.home)))
        pattern = payload["pattern"]
        limit = int(payload.get("limit", 100))
        regex = re.compile(pattern)
        matches = []
        for path in root.rglob("*"):
            if not path.is_file():
                continue
            try:
                content = path.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue
            for line_number, line in enumerate(content.splitlines(), start=1):
                if regex.search(line):
                    matches.append({"file": str(path), "line": line_number, "text": line})
                    if len(matches) >= limit:
                        return {"root": str(root), "matches": matches}
        return {"root": str(root), "matches": matches}
