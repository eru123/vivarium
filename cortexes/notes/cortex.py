from __future__ import annotations

import uuid
from datetime import datetime, timezone
from typing import Any

from soma.cortex import Cortex


class NotesCortex(Cortex):
    name = "notes"
    version = "0.0.1"
    description = "Simple notes with tags and search."
    methods = ["add", "list", "search"]

    def handle(self, method: str, payload: dict[str, Any]) -> dict[str, Any]:
        if method == "add":
            return self.add(payload)
        if method == "list":
            return {"notes": self.load_json("notes.json", [])}
        if method == "search":
            return self.search(payload)
        raise ValueError(f"unknown method: {method}")

    def add(self, payload: dict[str, Any]) -> dict[str, Any]:
        notes = self.load_json("notes.json", [])
        note = {
            "id": uuid.uuid4().hex,
            "title": payload.get("title", ""),
            "body": payload.get("body", ""),
            "tags": payload.get("tags", []),
            "created": datetime.now(timezone.utc).isoformat(),
        }
        notes.append(note)
        self.save_json("notes.json", notes)
        return {"note": note}

    def search(self, payload: dict[str, Any]) -> dict[str, Any]:
        query = payload.get("query", "").lower()
        tags = payload.get("tags", [])
        matches = []
        for note in self.load_json("notes.json", []):
            text = f"{note.get('title', '')} {note.get('body', '')}".lower()
            if query and query not in text:
                continue
            if tags and not set(tags).intersection(note.get("tags", [])):
                continue
            matches.append(note)
        return {"notes": matches}
