from __future__ import annotations

from dataclasses import asdict, dataclass

from backend.utils.constants import BATTERY_CAPACITY_KWH


@dataclass(frozen=True)
class BatteryStatus:
    percentage: float
    remaining_kwh: float
    efficiency_km_per_kwh: float
    estimated_range_km: float
    temperature_c: float
    capacity_kwh: float = BATTERY_CAPACITY_KWH

    def to_dict(self) -> dict:
        return {**asdict(self), "is_estimate": True, "source": "simulation"}
