from __future__ import annotations

from backend.database.db import Database
from backend.models.telemetry import TelemetrySample
from backend.utils.helpers import utc_now


class TelemetryRepository:
    def __init__(self, db: Database):
        self.db = db

    def start_session(self, scenario: str) -> int:
        now = utc_now()
        self.db.execute("UPDATE simulation_sessions SET ended_at=? WHERE ended_at IS NULL", (now,))
        return self.db.execute(
            "INSERT INTO simulation_sessions (scenario, started_at) VALUES (?,?)", (scenario, now))

    def current_session(self) -> int | None:
        rows = self.db.query("SELECT id FROM simulation_sessions ORDER BY id DESC LIMIT 1")
        return rows[0]["id"] if rows else None

    def add_many(self, samples: list[TelemetrySample]) -> None:
        now = utc_now()
        with self.db.connect() as conn:
            conn.executemany(
                "INSERT INTO battery_telemetry (session_id, sim_time_s, battery_percentage,"
                " temperature, estimated_range, speed, odometer_km, recorded_at)"
                " VALUES (?,?,?,?,?,?,?,?)",
                [(s.session_id, s.sim_time_s, s.battery_percentage, s.temperature,
                  s.estimated_range, s.speed, s.odometer_km, now) for s in samples],
            )

    def history(self, session_id: int, limit: int = 300) -> list[dict]:
        rows = self.db.query(
            "SELECT * FROM battery_telemetry WHERE session_id=? ORDER BY sim_time_s DESC LIMIT ?",
            (session_id, limit))
        return rows[::-1]
