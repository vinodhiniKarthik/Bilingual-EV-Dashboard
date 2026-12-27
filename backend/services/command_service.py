"""Approved command handlers. A voice command can only reach the functions listed here."""
from __future__ import annotations

from backend.services.alert_service import AlertService
from backend.services.analytics_service import AnalyticsService
from backend.services.battery_service import BatteryService
from backend.services.vehicle_service import VehicleService
from backend.utils.constants import Intent


class CommandService:
    def __init__(self, vehicle: VehicleService, battery: BatteryService,
                 analytics: AnalyticsService, alerts: AlertService):
        self.vehicle, self.battery = vehicle, battery
        self.analytics, self.alerts = analytics, alerts
        self._handlers = {
            Intent.GET_BATTERY_STATUS: self._battery,
            Intent.GET_RANGE: self._battery,
            Intent.GET_SPEED: self._status,
            Intent.GET_TEMPERATURE: self._status,
            Intent.GET_VEHICLE_STATUS: self._status,
            Intent.TURN_LIGHTS_ON: lambda: self.vehicle.set_headlights(True),
            Intent.TURN_LIGHTS_OFF: lambda: self.vehicle.set_headlights(False),
            Intent.SET_MODE_ECO: lambda: self.vehicle.set_drive_mode("eco"),
            Intent.SET_MODE_NORMAL: lambda: self.vehicle.set_drive_mode("normal"),
            Intent.SET_MODE_SPORT: lambda: self.vehicle.set_drive_mode("sport"),
            Intent.GET_BATTERY_ANALYTICS: self._analytics,
            Intent.GET_ALERTS: lambda: {"alerts": self.alerts.active("en")},
            Intent.HELP: lambda: {},
        }

    def execute(self, intent: str) -> dict | None:
        """Return data for the response, or None when the intent is not executable."""
        handler = self._handlers.get(intent)
        return handler() if handler else None

    def _battery(self) -> dict:
        return self.battery.status().to_dict()

    def _status(self) -> dict:
        data = self.vehicle.status()
        data["estimated_range_km"] = self.battery.status().estimated_range_km
        return data

    def _analytics(self) -> dict:
        self.vehicle.status()
        return self.analytics.battery(self.vehicle.simulation.session_id)
