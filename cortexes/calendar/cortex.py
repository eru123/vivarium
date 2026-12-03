from __future__ import annotations

import uuid
from datetime import datetime, timezone
from typing import Any

from soma.cortex import Cortex


class CalendarCortex(Cortex):
    name = "calendar"
    version = "0.0.1"
    description = "A simple local calendar and reminders."
    methods = ["events", "reminders", "add", "remove"]

    def handle(self, method: str, payload: dict[str, Any]) -> dict[str, Any]:
        if method == "events":
            return self.events(payload)
        if method == "reminders":
            return self.reminders(payload)
        if method == "add":
            return self.add(payload)
        if method == "remove":
            return self.remove(payload)
        raise ValueError(f"unknown method: {method}")

    def events(self, payload: dict[str, Any]) -> dict[str, Any]:
        events = self.load_json("calendar.json", [])
        start = payload.get("from")
        end = payload.get("to")
        if start:
            events = [event for event in events if event.get("start", "") >= start]
        if end:
            events = [event for event in events if event.get("start", "") <= end]
        events.sort(key=lambda event: event.get("start", ""))
        return {"events": events}

    def reminders(self, payload: dict[str, Any]) -> dict[str, Any]:
        within_s = int(payload.get("within_s", 3600))
        now = datetime.now(timezone.utc)
        limit = now.timestamp() + within_s
        reminders = []
        for event in self.load_json("calendar.json", []):
            try:
                start = datetime.fromisoformat(event["start"].replace("Z", "+00:00"))
            except (KeyError, ValueError):
                continue
            if start.timestamp() <= limit:
                reminders.append(event)
        reminders.sort(key=lambda event: event.get("start", ""))
        return {"reminders": reminders}

    def add(self, payload: dict[str, Any]) -> dict[str, Any]:
        events = self.load_json("calendar.json", [])
        event = {
            "id": uuid.uuid4().hex,
            "title": payload["title"],
            "start": payload["start"],
            "end": payload.get("end"),
            "notes": payload.get("notes", ""),
        }
        events.append(event)
        self.save_json("calendar.json", events)
        return {"event": event}

    def remove(self, payload: dict[str, Any]) -> dict[str, Any]:
        event_id = payload["id"]
        events = self.load_json("calendar.json", [])
        remaining = [event for event in events if event.get("id") != event_id]
        self.save_json("calendar.json", remaining)
        return {"id": event_id, "removed": len(remaining) != len(events)}
