from __future__ import annotations

import socket
import sys
import uuid
from typing import Any

from . import config, protocol


class SomaClient:
    def __init__(self) -> None:
        self._conn: Any = None
        self._file: Any = None

    def connect(self) -> None:
        path = config.socket_path()
        if sys.platform == "win32":
            import win32file

            self._conn = win32file.CreateFile(
                path,
                win32file.GENERIC_READ | win32file.GENERIC_WRITE,
                0,
                None,
                win32file.OPEN_EXISTING,
                0,
                None,
            )
        else:
            self._conn = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
            self._conn.connect(path)
            self._file = self._conn.makefile("rb")

    def _send(self, data: bytes) -> None:
        if sys.platform == "win32":
            import win32file

            win32file.WriteFile(self._conn, data)
        else:
            self._conn.sendall(data)

    def _recv_line(self) -> bytes:
        if sys.platform == "win32":
            import pywintypes
            import win32file

            buffer = b""
            while not buffer.endswith(b"\n"):
                try:
                    _, chunk = win32file.ReadFile(self._conn, 65536)
                except pywintypes.error as exc:
                    if exc.winerror == 109:  # ERROR_BROKEN_PIPE
                        break
                    raise
                if not chunk:
                    break
                buffer += chunk
            return buffer
        return self._file.readline()

    def invoke(self, method: str, payload: dict | None = None) -> dict:
        request_id = uuid.uuid4().hex
        self._send(protocol.encode(protocol.request(method, payload, request_id)))
        while True:
            line = self._recv_line()
            if not line:
                raise RuntimeError("connection closed")
            message = protocol.decode(line)
            if message.get("id") == request_id:
                if not message.get("ok"):
                    raise RuntimeError(message.get("error", "unknown error"))
                return message.get("result", {})

    def close(self) -> None:
        try:
            if self._file is not None:
                self._file.close()
        except Exception:
            pass
        try:
            if self._conn is not None:
                self._conn.close()
        except Exception:
            pass
