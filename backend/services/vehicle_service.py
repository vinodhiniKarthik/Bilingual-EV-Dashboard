"""Virtual vehicle operations."""
from __future__ import annotations

from backend.services.simulation_service import SimulationService
from backend.utils.constants import DRIVE_MODES, SCENARIOS
from backend.utils.validators import ValidationError


class VehicleService:
    def __init__(self, simulation: SimulationService):
        self.simulation = simulation

    def status(self) -> dict:
        state = self.simulation.current()
        data = state.to_dict()
        for key in ("battery_percentage", "speed_kmh", "temperature_c", "odometer_km"):
            data[key] = round(data[key], 1)
        data["source"] = "simulation"
        return data

    def set_headlights(self, on: bool) -> dict:
        if not isinstance(on, bool):
            raise ValidationError("'on' must be true or false")
        self.simulation.mutate(headlights_on=on)
        return self.status()

    def set_drive_mode(self, mode: str) -> dict:
        if mode not in DRIVE_MODES:
            raise ValidationError(f"'mode' must be one of {', '.join(DRIVE_MODES)}")
        self.simulation.mutate(drive_mode=mode)
        return self.status()

    def start(self) -> dict:
        self.simulation.mutate(running=True)
        return self.status()

    def stop(self) -> dict:
        self.simulation.mutate(running=False)
        return self.status()

    def reset(self, scenario: str = "normal") -> dict:
        if scenario not in SCENARIOS:
            raise ValidationError(f"'scenario' must be one of {', '.join(SCENARIOS)}")
        self.simulation.reset(scenario)
        return self.status()
