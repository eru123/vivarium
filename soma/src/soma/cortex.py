from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Any


class Cortex:
    """Base class for a cortex (organ) inside the soma."""

    name = "cortex"
    version = "0.0.0"
    description = ""
    methods: list[str] = []

    def setup(self, context: dict[str, Any]) -> None:
        self.context = context
        self.home: Path = context["home"]
        self.data_dir: Path = context["data_dir"]
        self.config_dir: Path = context["config_dir"]
        self.logs_dir: Path = context["logs_dir"]
        self.logger: logging.Logger = context["logger"]
        self.invoke = context.get("invoke")

    def handle(self, method: str, payload: dict[str, Any]) -> dict[str, Any]:
        raise NotImplementedError

    def has_work(self) -> bool:
        return False

    def config(self, default: dict[str, Any] | None = None) -> dict[str, Any]:
        path = self.config_dir / f"{self.name}.json"
        if path.exists():
            return json.loads(path.read_text(encoding="utf-8"))
        return default or {}

    def secrets(self) -> dict[str, Any]:
        path = self.config_dir / "secrets.json"
        if path.exists():
            return json.loads(path.read_text(encoding="utf-8"))
        return {}

    def load_json(self, name: str, default: Any = None) -> Any:
        path = self.data_dir / name
        if path.exists():
            return json.loads(path.read_text(encoding="utf-8"))
        return default

    def save_json(self, name: str, data: Any) -> None:
        path = self.data_dir / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data, indent=2, default=str), encoding="utf-8")
