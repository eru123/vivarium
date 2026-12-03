from __future__ import annotations

import shutil
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from soma.cortex import Cortex


class FilesystemCortex(Cortex):
    name = "filesystem"
    version = "0.0.1"
    description = "Read and write files inside the allowed roots."
    methods = ["list", "read", "write", "exists", "mkdir", "remove"]

    def handle(self, method: str, payload: dict[str, Any]) -> dict[str, Any]:
        if method == "list":
            return self.list_dir(payload)
        if method == "read":
            return self.read(payload)
        if method == "write":
            return self.write(payload)
        if method == "exists":
            return self.exists(payload)
        if method == "mkdir":
            return self.mkdir(payload)
        if method == "remove":
            return self.remove(payload)
        raise ValueError(f"unknown method: {method}")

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

    def list_dir(self, payload: dict[str, Any]) -> dict[str, Any]:
        path = self.resolve(payload.get("path", str(self.home)))
        if not path.exists():
            return {"path": str(path), "entries": []}
        entries = []
        for entry in sorted(path.iterdir(), key=lambda item: item.name.lower()):
            try:
                stat = entry.stat()
                entries.append(
                    {
                        "name": entry.name,
                        "type": "dir" if entry.is_dir() else "file",
                        "size": stat.st_size,
                        "modified": datetime.fromtimestamp(stat.st_mtime, timezone.utc).isoformat(),
                    }
                )
            except OSError:
                continue
        return {"path": str(path), "entries": entries}

    def read(self, payload: dict[str, Any]) -> dict[str, Any]:
        path = self.resolve(payload["path"])
        max_bytes = int(payload.get("max_bytes", 1_000_000))
        data = path.read_bytes()[:max_bytes]
        return {"path": str(path), "content": data.decode("utf-8", errors="replace")}

    def write(self, payload: dict[str, Any]) -> dict[str, Any]:
        path = self.resolve(payload["path"])
        content = payload.get("content", "")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        return {"path": str(path), "bytes": len(content.encode("utf-8"))}

    def exists(self, payload: dict[str, Any]) -> dict[str, Any]:
        path = self.resolve(payload["path"])
        return {"path": str(path), "exists": path.exists()}

    def mkdir(self, payload: dict[str, Any]) -> dict[str, Any]:
        path = self.resolve(payload["path"])
        path.mkdir(parents=True, exist_ok=True)
        return {"path": str(path), "created": True}

    def remove(self, payload: dict[str, Any]) -> dict[str, Any]:
        if not payload.get("confirm"):
            raise PermissionError("remove requires confirm: true")
        path = self.resolve(payload["path"])
        if path == self.home.resolve():
            raise PermissionError("refusing to remove the data home")
        if path.is_dir():
            shutil.rmtree(path)
        elif path.exists():
            path.unlink()
        return {"path": str(path), "removed": True}
