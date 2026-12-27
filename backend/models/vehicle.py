from __future__ import annotations

from dataclasses import asdict, dataclass


@dataclass
class VehicleState:
    battery_percentage: float = 78.0
    speed_kmh: float = 0.0
    temperature_c: float = 30.0
    headlights_on: bool = False
    drive_mode: str = "normal"
    scenario: str = "normal"
    running: bool = True
    elapsed_s: float = 0.0
    odometer_km: float = 0.0

    @property
    def status(self) -> str:
        if not self.running:
            return "parked"
        if self.battery_percentage <= 0:
            return "depleted"
        return "driving" if self.speed_kmh >= 1 else "idle"

    def to_dict(self) -> dict:
        return {**asdict(self), "status": self.status}
