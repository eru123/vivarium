from __future__ import annotations

import sqlite3
from pathlib import Path
from typing import Any

from soma.cortex import Cortex


class DatabaseCortex(Cortex):
    name = "database"
    version = "0.0.1"
    description = "Runs SQLite queries against the soma database."
    methods = ["query", "execute", "tables"]

    @property
    def db_path(self) -> Path:
        return self.data_dir / "soma.db"

    def connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.db_path)
        connection.row_factory = sqlite3.Row
        return connection

    def handle(self, method: str, payload: dict[str, Any]) -> dict[str, Any]:
        if method == "query":
            return self.query(payload)
        if method == "execute":
            return self.execute(payload)
        if method == "tables":
            return self.tables()
        raise ValueError(f"unknown method: {method}")

    def query(self, payload: dict[str, Any]) -> dict[str, Any]:
        sql = payload["sql"]
        params = payload.get("params", [])
        with self.connect() as connection:
            rows = connection.execute(sql, params).fetchall()
            return {"rows": [dict(row) for row in rows], "count": len(rows)}

    def execute(self, payload: dict[str, Any]) -> dict[str, Any]:
        sql = payload["sql"]
        params = payload.get("params", [])
        with self.connect() as connection:
            cursor = connection.execute(sql, params)
            connection.commit()
            return {"rowcount": cursor.rowcount, "lastrowid": cursor.lastrowid}

    def tables(self) -> dict[str, Any]:
        with self.connect() as connection:
            rows = connection.execute("SELECT name FROM sqlite_master WHERE type = 'table'").fetchall()
            return {"tables": [row["name"] for row in rows]}
