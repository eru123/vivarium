from __future__ import annotations

import json
import urllib.error
import urllib.request
from typing import Any

from soma.cortex import Cortex


class HttpCortex(Cortex):
    name = "http"
    version = "0.0.1"
    description = "Makes HTTP requests."
    methods = ["get", "post", "request"]

    def handle(self, method: str, payload: dict[str, Any]) -> dict[str, Any]:
        if method == "get":
            return self.get(payload)
        if method == "post":
            return self.post(payload)
        if method == "request":
            return self.request(payload)
        raise ValueError(f"unknown method: {method}")

    def get(self, payload: dict[str, Any]) -> dict[str, Any]:
        return self.request({**payload, "method": "GET"})

    def post(self, payload: dict[str, Any]) -> dict[str, Any]:
        return self.request({**payload, "method": "POST"})

    def request(self, payload: dict[str, Any]) -> dict[str, Any]:
        url = payload["url"]
        method = payload.get("method", "GET").upper()
        headers = payload.get("headers", {})
        timeout = float(payload.get("timeout_s", 30))
        data = None
        if "json" in payload:
            data = json.dumps(payload["json"]).encode("utf-8")
            headers = {**headers, "Content-Type": "application/json"}
        elif "body" in payload:
            data = payload["body"].encode("utf-8")
        request = urllib.request.Request(url, data=data, headers=headers, method=method)
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                body = response.read().decode("utf-8", errors="replace")
                return {
                    "status": response.status,
                    "headers": dict(response.headers),
                    "body": body,
                }
        except urllib.error.HTTPError as exc:
            body = exc.read().decode("utf-8", errors="replace")
            return {
                "status": exc.code,
                "headers": dict(exc.headers),
                "body": body,
                "error": str(exc),
            }
