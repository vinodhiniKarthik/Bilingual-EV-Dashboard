"""Turns simulator states into telemetry samples at a fixed simulated interval."""
from __future__ import annotations

from backend.models.telemetry import TelemetrySample
from backend.models.vehicle import VehicleState
from simulation.battery_simulator import efficiency, estimated_range_km

SAMPLE_EVERY_S = 30.0


def sample(state: VehicleState, session_id: int) -> TelemetrySample:
    rng = estimated_range_km(state.battery_percentage, efficiency(state.drive_mode, state.speed_kmh))
    return TelemetrySample(
        session_id=session_id,
        sim_time_s=round(state.elapsed_s, 1),
        battery_percentage=round(state.battery_percentage, 3),
        temperature=round(state.temperature_c, 2),
        estimated_range=round(rng, 2),
        speed=round(state.speed_kmh, 2),
        odometer_km=round(state.odometer_km, 3),
    )


def is_due(before_s: float, after_s: float) -> bool:
    return int(after_s // SAMPLE_EVERY_S) > int(before_s // SAMPLE_EVERY_S)
