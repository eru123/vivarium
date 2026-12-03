from __future__ import annotations

import zipfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from soma.cortex import Cortex

EXCLUDED = {"python", "venv", "bin", ".git", "logs", "cache", "tmp", "backups"}


class BackupCortex(Cortex):
    name = "backup"
    version = "0.0.1"
    description = "Creates and restores zip backups of the data home."
    methods = ["create", "list", "restore"]

    @property
    def backup_dir(self) -> Path:
        path = self.data_dir / "backups"
        path.mkdir(parents=True, exist_ok=True)
        return path

    def handle(self, method: str, payload: dict[str, Any]) -> dict[str, Any]:
        if method == "create":
            return self.create(payload)
        if method == "list":
            return self.list_backups()
        if method == "restore":
            return self.restore(payload)
        raise ValueError(f"unknown method: {method}")

    def create(self, payload: dict[str, Any]) -> dict[str, Any]:
        name = payload.get("name") or datetime.now(timezone.utc).strftime("backup-%Y%m%dT%H%M%SZ")
        archive = self.backup_dir / f"{name}.zip"
        with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as zf:
            for path in self.home.rglob("*"):
                if not path.is_file():
                    continue
                relative = path.relative_to(self.home)
                if relative.parts and relative.parts[0] in EXCLUDED:
                    continue
                zf.write(path, relative)
        return {"backup": str(archive), "bytes": archive.stat().st_size}

    def list_backups(self) -> dict[str, Any]:
        backups = [
            {"name": path.stem, "path": str(path), "bytes": path.stat().st_size}
            for path in sorted(self.backup_dir.glob("*.zip"))
        ]
        return {"backups": backups}

    def restore(self, payload: dict[str, Any]) -> dict[str, Any]:
        if not payload.get("confirm"):
            raise PermissionError("restore requires confirm: true")
        name = payload["name"]
        archive = self.backup_dir / f"{name}.zip"
        if not archive.exists():
            raise FileNotFoundError(f"backup not found: {archive}")
        with zipfile.ZipFile(archive, "r") as zf:
            zf.extractall(self.home)
        return {"backup": str(archive), "restored": True}
