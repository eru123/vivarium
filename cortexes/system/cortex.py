from __future__ import annotations

import os
import platform
import shutil
import sys
from datetime import datetime, timezone
from typing import Any

import psutil

from soma.cortex import Cortex


class SystemCortex(Cortex):
    name = "system"
    version = "0.0.1"
    description = "System info, health, disk, memory, and processes."
    methods = ["info", "health", "disk", "memory", "processes"]

    def handle(self, method: str, payload: dict[str, Any]) -> dict[str, Any]:
        if method == "info":
            return self.info()
        if method == "health":
            return self.health()
        if method == "disk":
            return self.disk(payload)
        if method == "memory":
            return self.memory()
        if method == "processes":
            return self.processes(payload)
        raise ValueError(f"unknown method: {method}")

    def info(self) -> dict[str, Any]:
        return {
            "hostname": platform.node(),
            "os": platform.system(),
            "release": platform.release(),
            "version": platform.version(),
            "machine": platform.machine(),
            "python": sys.version.split()[0],
            "cpu_count": os.cpu_count(),
            "soma_home": str(self.home),
        }

    def health(self) -> dict[str, Any]:
        disk = shutil.disk_usage(self.home)
        memory = psutil.virtual_memory()
        load = os.getloadavg() if hasattr(os, "getloadavg") else None
        return {
            "ok": True,
            "disk_percent": round(disk.used / disk.total * 100, 1) if disk.total else 0,
            "memory_percent": round(memory.percent, 1),
            "load_average": list(load) if load else None,
            "uptime_s": round(datetime.now().timestamp() - psutil.boot_time(), 1),
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }

    def disk(self, payload: dict[str, Any]) -> dict[str, Any]:
        path = payload.get("path", str(self.home))
        usage = shutil.disk_usage(path)
        return {
            "path": path,
            "total": usage.total,
            "used": usage.used,
            "free": usage.free,
            "percent": round(usage.used / usage.total * 100, 1) if usage.total else 0,
        }

    def memory(self) -> dict[str, Any]:
        memory = psutil.virtual_memory()
        swap = psutil.swap_memory()
        return {
            "total": memory.total,
            "available": memory.available,
            "used": memory.used,
            "percent": round(memory.percent, 1),
            "swap_total": swap.total,
            "swap_used": swap.used,
        }

    def processes(self, payload: dict[str, Any]) -> dict[str, Any]:
        limit = int(payload.get("limit", 50))
        rows = []
        for proc in psutil.process_iter(["pid", "name", "cpu_percent", "memory_percent"]):
            try:
                rows.append(
                    {
                        "pid": proc.info["pid"],
                        "name": proc.info["name"],
                        "cpu_percent": proc.info["cpu_percent"] or 0.0,
                        "memory_percent": round(proc.info["memory_percent"] or 0.0, 2),
                    }
                )
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue
        rows.sort(key=lambda row: row["memory_percent"], reverse=True)
        return {"processes": rows[:limit], "count": len(rows)}
