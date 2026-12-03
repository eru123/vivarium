from __future__ import annotations

import importlib.util
import inspect
import sys
from pathlib import Path
from typing import Any

from .cortex import Cortex


class CortexManager:
    def __init__(self, cortex_dir: Path) -> None:
        self.cortex_dir = cortex_dir
        self.cortexes: dict[str, Cortex] = {}
        self.methods: dict[str, tuple[str, str]] = {}

    def load_all(self, context: dict[str, Any]) -> None:
        if not self.cortex_dir.exists():
            return
        for cortex_file in sorted(self.cortex_dir.glob("*/cortex.py")):
            self.load_cortex(cortex_file, context)

    def load_cortex(self, cortex_file: Path, context: dict[str, Any]) -> None:
        module_name = f"soma_cortex_{cortex_file.parent.name}"
        spec = importlib.util.spec_from_file_location(module_name, cortex_file)
        if spec is None or spec.loader is None:
            return
        module = importlib.util.module_from_spec(spec)
        sys.modules[module_name] = module
        spec.loader.exec_module(module)
        cortex_class = None
        for _, obj in inspect.getmembers(module, inspect.isclass):
            if issubclass(obj, Cortex) and obj is not Cortex:
                cortex_class = obj
                break
        if cortex_class is None:
            return
        cortex = cortex_class()
        cortex.setup(context)
        self.register(cortex)

    def register(self, cortex: Cortex) -> None:
        self.cortexes[cortex.name] = cortex
        for method in cortex.methods:
            self.methods[f"{cortex.name}.{method}"] = (cortex.name, method)

    def invoke(self, method: str, payload: dict[str, Any]) -> dict[str, Any]:
        if method not in self.methods:
            raise ValueError(f"unknown method: {method}")
        name, cortex_method = self.methods[method]
        return self.cortexes[name].handle(cortex_method, payload)

    def list(self) -> list[dict[str, Any]]:
        return [
            {
                "name": cortex.name,
                "version": cortex.version,
                "description": cortex.description,
                "methods": cortex.methods,
            }
            for cortex in self.cortexes.values()
        ]

    def status(self) -> list[dict[str, Any]]:
        return [
            {"name": cortex.name, "version": cortex.version, "loaded": True}
            for cortex in self.cortexes.values()
        ]

    def has_work(self) -> bool:
        return any(cortex.has_work() for cortex in self.cortexes.values())
