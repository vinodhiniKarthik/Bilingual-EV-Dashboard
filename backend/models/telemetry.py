from __future__ import annotations

from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class TelemetrySample:
    session_id: int
    sim_time_s: float
    battery_percentage: float
    temperature: float
    estimated_range: float
    speed: float
    odometer_km: float

    def to_dict(self) -> dict:
        return asdict(self)
