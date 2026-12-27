from __future__ import annotations

from backend.database.repositories.telemetry_repository import TelemetryRepository
from backend.models.battery import BatteryStatus
from backend.services.simulation_service import SimulationService
from backend.utils.constants import BATTERY_CAPACITY_KWH
from simulation.battery_simulator import efficiency, estimated_range_km


class BatteryService:
    def __init__(self, simulation: SimulationService, telemetry: TelemetryRepository):
        self.simulation, self.telemetry = simulation, telemetry

    def status(self) -> BatteryStatus:
        s = self.simulation.current()
        eff = efficiency(s.drive_mode, s.speed_kmh)
        return BatteryStatus(
            percentage=round(s.battery_percentage, 1),
            remaining_kwh=round(s.battery_percentage / 100 * BATTERY_CAPACITY_KWH, 2),
            efficiency_km_per_kwh=round(eff, 2),
            estimated_range_km=round(estimated_range_km(s.battery_percentage, eff), 1),
            temperature_c=round(s.temperature_c, 1),
        )

    def history(self, limit: int = 300) -> list[dict]:
        self.simulation.current()
        return self.telemetry.history(self.simulation.session_id, limit)
