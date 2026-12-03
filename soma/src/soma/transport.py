from __future__ import annotations

import os
import socket
import sys
from typing import Any


class UnixConnection:
    def __init__(self, conn: socket.socket) -> None:
        self._conn = conn
        self._file = conn.makefile("rb")

    def recv_line(self) -> bytes:
        return self._file.readline()

    def send(self, data: bytes) -> None:
        self._conn.sendall(data)

    def close(self) -> None:
        try:
            self._file.close()
        except Exception:
            pass
        try:
            self._conn.close()
        except Exception:
            pass


class UnixServer:
    def __init__(self, path: str) -> None:
        self.path = path
        if os.path.exists(path):
            os.unlink(path)
        self._server = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        self._server.bind(path)
        self._server.listen(8)

    def accept(self) -> UnixConnection:
        conn, _ = self._server.accept()
        return UnixConnection(conn)

    def close(self) -> None:
        try:
            self._server.close()
        except Exception:
            pass
        try:
            os.unlink(self.path)
        except FileNotFoundError:
            pass


class WindowsConnection:
    def __init__(self, pipe: Any) -> None:
        self._pipe = pipe

    def recv_line(self) -> bytes:
        import pywintypes
        import win32file

        buffer = b""
        while not buffer.endswith(b"\n"):
            try:
                _, chunk = win32file.ReadFile(self._pipe, 65536)
            except pywintypes.error as exc:
                if exc.winerror == 109:  # ERROR_BROKEN_PIPE
                    return b""
                raise
            if not chunk:
                break
            buffer += chunk
        return buffer

    def send(self, data: bytes) -> None:
        import win32file

        win32file.WriteFile(self._pipe, data)

    def close(self) -> None:
        try:
            self._pipe.close()
        except Exception:
            pass


class WindowsServer:
    def __init__(self, path: str) -> None:
        self.path = path
        self._pipe = None

    def _create_pipe(self) -> None:
        import win32pipe

        self._pipe = win32pipe.CreateNamedPipe(
            self.path,
            win32pipe.PIPE_ACCESS_DUPLEX,
            win32pipe.PIPE_TYPE_BYTE | win32pipe.PIPE_READMODE_BYTE | win32pipe.PIPE_WAIT,
            win32pipe.PIPE_UNLIMITED_INSTANCES,
            65536,
            65536,
            0,
            None,
        )

    def accept(self) -> WindowsConnection:
        import win32pipe

        if self._pipe is None:
            self._create_pipe()
        win32pipe.ConnectNamedPipe(self._pipe, None)
        pipe, self._pipe = self._pipe, None
        return WindowsConnection(pipe)

    def close(self) -> None:
        if self._pipe is not None:
            try:
                self._pipe.close()
            except Exception:
                pass
            self._pipe = None


def create_server(path: str) -> UnixServer | WindowsServer:
    if sys.platform == "win32":
        return WindowsServer(path)
    return UnixServer(path)
