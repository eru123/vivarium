from __future__ import annotations

import subprocess
from pathlib import Path


def checkpoint(home: Path, message: str) -> bool:
    if not (home / ".git").exists():
        return False
    subprocess.run(["git", "-C", str(home), "add", "."], check=False, capture_output=True)
    result = subprocess.run(
        [
            "git",
            "-C",
            str(home),
            "-c",
            "user.name=soma",
            "-c",
            "user.email=soma@local",
            "commit",
            "-m",
            message,
        ],
        check=False,
        capture_output=True,
    )
    return result.returncode == 0
