from __future__ import annotations

from backend.database.db import Database
from backend.utils.helpers import mask_sensitive, utc_now


class CommandRepository:
    def __init__(self, db: Database):
        self.db = db

    def add(self, text: str, language: str, intent: str, confidence: float,
            status: str, response: str, latency_ms: float, source: str) -> int:
        return self.db.execute(
            "INSERT INTO voice_commands (recognized_text, language, detected_intent, confidence,"
            " execution_status, response, latency_ms, source, timestamp)"
            " VALUES (?,?,?,?,?,?,?,?,?)",
            (mask_sensitive(text), language, intent, confidence, status,
             response, latency_ms, source, utc_now()),
        )

    def get(self, command_id: int) -> dict | None:
        rows = self.db.query("SELECT * FROM voice_commands WHERE id=?", (command_id,))
        return rows[0] if rows else None

    def recent(self, limit: int = 50) -> list[dict]:
        return self.db.query("SELECT * FROM voice_commands ORDER BY id DESC LIMIT ?", (limit,))

    def all(self) -> list[dict]:
        return self.db.query("SELECT * FROM voice_commands ORDER BY id")

    def clear(self) -> None:
        self.db.execute("DELETE FROM voice_commands")
