from __future__ import annotations

import json
import urllib.request
from datetime import datetime, timezone
from typing import Any

from soma.cortex import Cortex


class NotifierCortex(Cortex):
    name = "notifier"
    version = "0.0.1"
    description = "Writes notifications and optionally calls a webhook."
    methods = ["notify", "list"]

    def handle(self, method: str, payload: dict[str, Any]) -> dict[str, Any]:
        if method == "notify":
            return self.notify(payload)
        if method == "list":
            return self.list_notifications()
        raise ValueError(f"unknown method: {method}")

    def notify(self, payload: dict[str, Any]) -> dict[str, Any]:
        notifications = self.load_json("notifications.json", [])
        notification = {
            "title": payload.get("title", ""),
            "message": payload.get("message", ""),
            "level": payload.get("level", "info"),
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
        notifications.append(notification)
        self.save_json("notifications.json", notifications[-500:])

        webhook = self.config().get("webhook_url")
        if webhook:
            data = {
                "title": notification["title"],
                "message": notification["message"],
                "level": notification["level"],
            }
            request = urllib.request.Request(
                webhook,
                data=json.dumps(data).encode("utf-8"),
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            urllib.request.urlopen(request, timeout=10)

        return {"notification": notification}

    def list_notifications(self) -> dict[str, Any]:
        return {"notifications": self.load_json("notifications.json", [])}
