from __future__ import annotations

from dataclasses import asdict, dataclass

from backend.utils.constants import CRITICAL_BATTERY_DEFAULT, HIGH_TEMP_DEFAULT, LOW_BATTERY_DEFAULT


@dataclass
class UserSettings:
    language: str = "en"
    voice_enabled: bool = True
    speech_rate: float = 1.0
    alerts_enabled: bool = True
    low_battery_threshold: float = LOW_BATTERY_DEFAULT
    critical_battery_threshold: float = CRITICAL_BATTERY_DEFAULT
    high_temperature_limit: float = HIGH_TEMP_DEFAULT
    speed_unit: str = "kmh"
    online_tamil_voice: bool = True

    def to_dict(self) -> dict:
        return asdict(self)
