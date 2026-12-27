from __future__ import annotations

import json
from dataclasses import fields

from backend.database.db import Database
from backend.models.user_settings import UserSettings
from backend.utils.constants import LANGUAGES
from backend.utils.validators import ValidationError

_LIMITS = {
    "speech_rate": (0.5, 2.0),
    "low_battery_threshold": (5.0, 50.0),
    "critical_battery_threshold": (1.0, 30.0),
    "high_temperature_limit": (30.0, 70.0),
}
_CHOICES = {"language": LANGUAGES, "speed_unit": ("kmh", "mph")}


class SettingsRepository:
    def __init__(self, db: Database):
        self.db = db

    def get(self) -> UserSettings:
        known = {f.name for f in fields(UserSettings)}
        stored = {r["key"]: json.loads(r["value"])
                  for r in self.db.query("SELECT key, value FROM user_settings")}
        return UserSettings(**{k: v for k, v in stored.items() if k in known})

    def update(self, changes: dict) -> UserSettings:
        current = self.get().to_dict()
        for key, value in changes.items():
            if key not in current:
                raise ValidationError(f"Unknown setting '{key}'")
            if key in _CHOICES:
                if value not in _CHOICES[key]:
                    raise ValidationError(f"Invalid value for '{key}'")
            elif isinstance(current[key], bool):
                if not isinstance(value, bool):
                    raise ValidationError(f"'{key}' must be true or false")
            else:
                low, high = _LIMITS[key]
                if isinstance(value, bool) or not isinstance(value, (int, float)) or not low <= value <= high:
                    raise ValidationError(f"'{key}' must be between {low} and {high}")
                value = float(value)
            current[key] = value
        if current["critical_battery_threshold"] >= current["low_battery_threshold"]:
            raise ValidationError("Critical threshold must be lower than the low threshold")
        with self.db.connect() as conn:
            conn.executemany(
                "INSERT INTO user_settings(key, value) VALUES(?,?)"
                " ON CONFLICT(key) DO UPDATE SET value=excluded.value",
                [(k, json.dumps(current[k])) for k in changes])
        return self.get()
