from __future__ import annotations

from backend.database.db import Database
from backend.utils.helpers import utc_now


class AlertRepository:
    def __init__(self, db: Database):
        self.db = db

    def open_codes(self) -> set[str]:
        rows = self.db.query("SELECT code FROM alerts WHERE resolved_at IS NULL")
        return {r["code"] for r in rows}

    def raise_alert(self, code: str, severity: str, value: float | None, transient: bool = False) -> None:
        now = utc_now()
        self.db.execute(
            "INSERT INTO alerts (code, severity, value, created_at, resolved_at) VALUES (?,?,?,?,?)",
            (code, severity, value, now, now if transient else None))

    def resolve(self, code: str) -> None:
        self.db.execute("UPDATE alerts SET resolved_at=? WHERE code=? AND resolved_at IS NULL",
                        (utc_now(), code))

    def resolve_all(self) -> None:
        self.db.execute("UPDATE alerts SET resolved_at=? WHERE resolved_at IS NULL", (utc_now(),))

    def recent(self, limit: int = 50) -> list[dict]:
        return self.db.query("SELECT * FROM alerts ORDER BY id DESC LIMIT ?", (limit,))
