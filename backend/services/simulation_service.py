"""Owns the persistent vehicle state and advances it lazily from the wall clock.

No background thread: each read first simulates the time that has passed.
"""
from __future__ import annotations

import json
import threading
import time
from dataclasses import asdict

from backend.database.db import Database
from backend.database.repositories.telemetry_repository import TelemetryRepository
from backend.models.vehicle import VehicleState
from backend.services.alert_service import AlertService
from backend.utils.helpers import utc_now
from simulation import telemetry_generator, vehicle_simulator

MAX_CATCHUP_S = 3600.0  # never simulate more than one hour in a single request


class SimulationService:
    def __init__(self, db: Database, telemetry: TelemetryRepository, alerts: AlertService,
                 time_scale: float = 30.0, clock=time.monotonic):
        self.db, self.telemetry, self.alerts = db, telemetry, alerts
        self.time_scale, self.clock = time_scale, clock
        self.lock = threading.RLock()
        self._last = clock()
        self._pending = 0.0
        self.state = self._load()
        self.session_id = telemetry.current_session()
        if self.state is None or self.session_id is None:
            self.reset("normal")

    def _load(self) -> VehicleState | None:
        rows = self.db.query("SELECT state_json FROM vehicle_state WHERE id=1")
        return VehicleState(**json.loads(rows[0]["state_json"])) if rows else None

    def _save(self) -> None:
        self.db.execute(
            "INSERT INTO vehicle_state (id, state_json, updated_at) VALUES (1,?,?)"
            " ON CONFLICT(id) DO UPDATE SET state_json=excluded.state_json, updated_at=excluded.updated_at",
            (json.dumps(asdict(self.state)), utc_now()))

    def advance(self, sim_seconds: float) -> VehicleState:
        """Simulate an exact amount of time (also used by tests and demo seeding)."""
        with self.lock:
            samples = []
            self._pending += sim_seconds
            while self._pending >= vehicle_simulator.STEP_S:
                before = self.state.elapsed_s
                vehicle_simulator.step(self.state)
                self._pending -= vehicle_simulator.STEP_S
                if telemetry_generator.is_due(before, self.state.elapsed_s):
                    samples.append(telemetry_generator.sample(self.state, self.session_id))
            if samples:
                self.telemetry.add_many(samples)
            self._save()
            self.alerts.evaluate(self.state)
            return self.state

    def current(self) -> VehicleState:
        with self.lock:
            now = self.clock()
            delta = min((now - self._last) * self.time_scale, MAX_CATCHUP_S)
            self._last = now
            return self.advance(delta)

    def mutate(self, **changes) -> VehicleState:
        with self.lock:
            self.current()
            for key, value in changes.items():
                setattr(self.state, key, value)
            if not self.state.running:
                self.state.speed_kmh = 0.0
            self._save()
            self.alerts.evaluate(self.state)
            return self.state

    def reset(self, scenario: str = "normal") -> VehicleState:
        with self.lock:
            self.state = vehicle_simulator.scenario_state(scenario)
            self.session_id = self.telemetry.start_session(scenario)
            self._pending, self._last = 0.0, self.clock()
            self.alerts.resolve_all()
            self.telemetry.add_many([telemetry_generator.sample(self.state, self.session_id)])
            self._save()
            self.alerts.evaluate(self.state)
            return self.state
