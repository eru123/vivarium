from __future__ import annotations

from pathlib import Path
from typing import Any

from soma.cortex import Cortex


class DocumentsCortex(Cortex):
    name = "documents"
    version = "0.0.1"
    description = "Creates and reads simple documents."
    methods = ["create_markdown", "read"]

    @property
    def docs_dir(self) -> Path:
        path = self.data_dir / "documents"
        path.mkdir(parents=True, exist_ok=True)
        return path

    def handle(self, method: str, payload: dict[str, Any]) -> dict[str, Any]:
        if method == "create_markdown":
            return self.create_markdown(payload)
        if method == "read":
            return self.read(payload)
        raise ValueError(f"unknown method: {method}")

    def resolve(self, path_value: str) -> Path:
        path = (self.docs_dir / path_value).resolve()
        root = self.docs_dir.resolve()
        if root not in path.parents and path != root:
            raise PermissionError(f"document is outside the documents directory: {path}")
        return path

    def create_markdown(self, payload: dict[str, Any]) -> dict[str, Any]:
        path = self.resolve(payload["path"])
        content = payload.get("content", "")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        return {"path": str(path), "bytes": len(content.encode("utf-8"))}

    def read(self, payload: dict[str, Any]) -> dict[str, Any]:
        path = self.resolve(payload["path"])
        content = path.read_text(encoding="utf-8", errors="replace")
        return {"path": str(path), "content": content}
