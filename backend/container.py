"""Wires repositories and services together (simple dependency injection)."""
from __future__ import annotations

from dataclasses import dataclass

from backend.core.voice_engine import VoiceEngine
from backend.database.db import Database
from backend.database.repositories.alert_repository import AlertRepository
from backend.database.repositories.command_repository import CommandRepository
from backend.database.repositories.settings_repository import SettingsRepository
from backend.database.repositories.telemetry_repository import TelemetryRepository
from backend.services.alert_service import AlertService
from backend.services.analytics_service import AnalyticsService
from backend.services.battery_service import BatteryService
from backend.services.command_service import CommandService
from backend.services.localization_service import LocalizationService
from backend.services.simulation_service import SimulationService
from backend.services.vehicle_service import VehicleService


@dataclass
class Container:
    db: Database
    localization: LocalizationService
    settings: SettingsRepository
    telemetry: TelemetryRepository
    commands: CommandRepository
    alerts: AlertService
    simulation: SimulationService
    vehicle: VehicleService
    battery: BatteryService
    analytics: AnalyticsService
    voice: VoiceEngine


def build_container(config) -> Container:
    db = Database(config["DB_PATH"])
    db.init_schema()
    localization = LocalizationService()
    settings = SettingsRepository(db)
    telemetry = TelemetryRepository(db)
    commands = CommandRepository(db)
    alerts = AlertService(AlertRepository(db), settings, localization)
    simulation = SimulationService(db, telemetry, alerts, time_scale=config["TIME_SCALE"])
    vehicle = VehicleService(simulation)
    battery = BatteryService(simulation, telemetry)
    analytics = AnalyticsService(telemetry, commands)
    executor = CommandService(vehicle, battery, analytics, alerts)
    voice = VoiceEngine(executor, commands, alerts, localization)
    return Container(db, localization, settings, telemetry, commands, alerts,
                     simulation, vehicle, battery, analytics, voice)
