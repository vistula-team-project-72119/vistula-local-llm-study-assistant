"""Small SQLite repository. User text is stored only to support history."""

import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


SCHEMA = """
CREATE TABLE IF NOT EXISTS summaries (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    source_text TEXT NOT NULL,
    summary TEXT NOT NULL,
    key_points_json TEXT NOT NULL,
    model_tag TEXT NOT NULL,
    created_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_summaries_created_at ON summaries(created_at DESC);
"""


class SummaryRepository:
    def __init__(self, database_path: str):
        self.database_path = database_path

    def _connect(self) -> sqlite3.Connection:
        if self.database_path != ":memory:":
            Path(self.database_path).parent.mkdir(parents=True, exist_ok=True)
        connection = sqlite3.connect(self.database_path, timeout=5)
        connection.row_factory = sqlite3.Row
        return connection

    def initialize(self) -> None:
        with self._connect() as connection:
            connection.executescript(SCHEMA)

    def create(self, source_text: str, summary: str, key_points: list[str], model: str) -> dict[str, Any]:
        created_at = datetime.now(timezone.utc).isoformat()
        with self._connect() as connection:
            cursor = connection.execute(
                """INSERT INTO summaries (source_text, summary, key_points_json, model_tag, created_at)
                   VALUES (?, ?, ?, ?, ?)""",
                (source_text, summary, json.dumps(key_points, ensure_ascii=False), model, created_at),
            )
            row = connection.execute("SELECT * FROM summaries WHERE id = ?", (cursor.lastrowid,)).fetchone()
        return self._to_dict(row)

    def list(self, limit: int = 20) -> list[dict[str, Any]]:
        with self._connect() as connection:
            rows = connection.execute(
                "SELECT * FROM summaries ORDER BY id DESC LIMIT ?", (limit,)
            ).fetchall()
        return [self._to_dict(row) for row in rows]

    @staticmethod
    def _to_dict(row: sqlite3.Row) -> dict[str, Any]:
        return {
            "id": row["id"],
            "source_text": row["source_text"],
            "summary": row["summary"],
            "key_points": json.loads(row["key_points_json"]),
            "model": row["model_tag"],
            "created_at": row["created_at"],
        }
