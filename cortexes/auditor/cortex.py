from __future__ import annotations

import shutil
from datetime import datetime, timezone
from typing import Any

import psutil

from soma.cortex import Cortex


class AuditorCortex(Cortex):
    name = "auditor"
    version = "0.0.1"
    description = "Runs health and safety checks and reports issues."
    methods = ["check", "report"]

    def handle(self, method: str, payload: dict[str, Any]) -> dict[str, Any]:
        if method == "check":
            return self.check()
        if method == "report":
            return self.report()
        raise ValueError(f"unknown method: {method}")

    def check(self) -> dict[str, Any]:
        config = self.config()
        disk_threshold = float(config.get("disk_threshold", 90))
        memory_threshold = float(config.get("memory_threshold", 90))
        issues = []
        warnings = []

        disk = shutil.disk_usage(self.home)
        disk_percent = round(disk.used / disk.total * 100, 1) if disk.total else 0
        if disk_percent >= disk_threshold:
            issues.append({"type": "disk", "message": f"disk usage is {disk_percent}%", "value": disk_percent})
        elif disk_percent >= disk_threshold - 10:
            warnings.append({"type": "disk", "message": f"disk usage is {disk_percent}%", "value": disk_percent})

        memory = psutil.virtual_memory()
        if memory.percent >= memory_threshold:
            issues.append({"type": "memory", "message": f"memory usage is {memory.percent:.1f}%", "value": memory.percent})

        for name, job in self.load_json("scheduler.json", {}).items():
            if job.get("last_status") == "error":
                issues.append({"type": "scheduler", "message": f"job {name} failed: {job.get('last_error')}"})

        return {
            "ok": len(issues) == 0,
            "issues": issues,
            "warnings": warnings,
            "checked_at": datetime.now(timezone.utc).isoformat(),
        }

    def report(self) -> dict[str, Any]:
        result = self.check()
        lines = ["# Audit report", "", f"Checked: {result['checked_at']}", "", f"OK: {result['ok']}", ""]
        if result["issues"]:
            lines.append("## Issues")
            for issue in result["issues"]:
                lines.append(f"- {issue['type']}: {issue['message']}")
            lines.append("")
        if result["warnings"]:
            lines.append("## Warnings")
            for warning in result["warnings"]:
                lines.append(f"- {warning['type']}: {warning['message']}")
            lines.append("")
        return {**result, "markdown": "\n".join(lines)}
