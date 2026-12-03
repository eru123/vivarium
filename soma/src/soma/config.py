from __future__ import annotations

import os
import sys
from pathlib import Path

VERSION = "0.0.1"


def soma_home() -> Path:
    return Path(os.environ.get("SOMA_HOME") or Path.home() / ".soma-d")


def data_dir() -> Path:
    return soma_home() / "data"


def logs_dir() -> Path:
    return soma_home() / "logs"


def config_dir() -> Path:
    return soma_home() / "config"


def log_file() -> Path:
    return logs_dir() / "soma.log"


def socket_path() -> str:
    if sys.platform == "win32":
        return r"\\.\pipe\soma"
    return str(soma_home() / "soma.sock")
