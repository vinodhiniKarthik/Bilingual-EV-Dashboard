"""Project-wide constants: intents, vehicle parameters and thresholds."""
from __future__ import annotations

LANGUAGES = ("en", "ta")
MAX_COMMAND_LENGTH = 200

# Simulated vehicle (illustrative values, not any real model)
BATTERY_CAPACITY_KWH = 30.0
DRIVE_MODES = {
    # efficiency in km per kWh at moderate speed, speed cap in km/h
    "eco": {"efficiency": 7.0, "max_speed": 70.0},
    "normal": {"efficiency": 6.0, "max_speed": 100.0},
    "sport": {"efficiency": 4.8, "max_speed": 130.0},
}
SCENARIOS = ("normal", "highway", "low_battery", "overheating", "stopped")

LOW_BATTERY_DEFAULT = 20.0
CRITICAL_BATTERY_DEFAULT = 10.0
HIGH_TEMP_DEFAULT = 45.0


class Intent:
    GET_BATTERY_STATUS = "GET_BATTERY_STATUS"
    GET_RANGE = "GET_RANGE"
    GET_SPEED = "GET_SPEED"
    GET_TEMPERATURE = "GET_TEMPERATURE"
    TURN_LIGHTS_ON = "TURN_LIGHTS_ON"
    TURN_LIGHTS_OFF = "TURN_LIGHTS_OFF"
    GET_VEHICLE_STATUS = "GET_VEHICLE_STATUS"
    GET_BATTERY_ANALYTICS = "GET_BATTERY_ANALYTICS"
    SET_MODE_ECO = "SET_MODE_ECO"
    SET_MODE_NORMAL = "SET_MODE_NORMAL"
    SET_MODE_SPORT = "SET_MODE_SPORT"
    GET_ALERTS = "GET_ALERTS"
    HELP = "HELP"
    UNKNOWN = "UNKNOWN"


ALL_INTENTS = tuple(v for k, v in vars(Intent).items() if not k.startswith("_"))
