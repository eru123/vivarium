from __future__ import annotations

import json
import uuid
from typing import Any


def encode(message: dict[str, Any]) -> bytes:
    return (json.dumps(message, separators=(",", ":")) + "\n").encode("utf-8")


def decode(line: bytes | str) -> dict[str, Any]:
    if isinstance(line, bytes):
        line = line.decode("utf-8")
    return json.loads(line)


def request(method: str, payload: dict[str, Any] | None = None, request_id: str | None = None) -> dict[str, Any]:
    return {
        "id": request_id or uuid.uuid4().hex,
        "type": "request",
        "method": method,
        "payload": payload or {},
    }


def response(request_id: str, ok: bool, result: dict[str, Any] | None = None, error: str | None = None) -> dict[str, Any]:
    message: dict[str, Any] = {"id": request_id, "type": "response", "ok": ok}
    if ok:
        message["result"] = result or {}
    else:
        message["error"] = error or "unknown error"
    return message


def event(name: str, payload: dict[str, Any] | None = None) -> dict[str, Any]:
    return {"type": "event", "event": name, "payload": payload or {}}
