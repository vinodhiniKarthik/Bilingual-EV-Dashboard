"""Statistics over telemetry and command history using Pandas and NumPy."""
from __future__ import annotations

import numpy as np
import pandas as pd

from backend.database.repositories.command_repository import CommandRepository
from backend.database.repositories.telemetry_repository import TelemetryRepository
from backend.utils.constants import BATTERY_CAPACITY_KWH


class AnalyticsService:
    def __init__(self, telemetry: TelemetryRepository, commands: CommandRepository):
        self.telemetry, self.commands = telemetry, commands

    def battery(self, session_id: int) -> dict:
        df = pd.DataFrame(self.telemetry.history(session_id, 2000))
        empty = {"samples": len(df), "distance_km": 0.0, "energy_used_kwh": 0.0,
                 "avg_speed_kmh": 0.0, "avg_efficiency_km_per_kwh": None,
                 "max_temperature_c": None, "minutes_to_empty": None}
        if len(df) < 2:
            return empty
        distance = float(df.odometer_km.iloc[-1] - df.odometer_km.iloc[0])
        energy = float((df.battery_percentage.iloc[0] - df.battery_percentage.iloc[-1])
                       / 100 * BATTERY_CAPACITY_KWH)
        # Least-squares trend of the last 40 samples predicts time to empty.
        recent = df.tail(40)
        slope = np.polyfit(recent.sim_time_s, recent.battery_percentage, 1)[0]
        to_empty = float(df.battery_percentage.iloc[-1] / -slope / 60) if slope < -1e-6 else None
        return {
            "samples": int(len(df)),
            "distance_km": round(distance, 2),
            "energy_used_kwh": round(energy, 2),
            "avg_speed_kmh": round(float(df.speed.mean()), 1),
            "avg_efficiency_km_per_kwh": round(distance / energy, 2) if energy > 0.01 else None,
            "max_temperature_c": round(float(df.temperature.max()), 1),
            "minutes_to_empty": round(to_empty) if to_empty else None,
        }

    def voice(self) -> dict:
        df = pd.DataFrame(self.commands.all())
        if df.empty:
            return {"total": 0, "success_rate": None, "avg_latency_ms": None,
                    "by_language": {}, "by_intent": {}}
        by_language = {
            lang: {"total": int(len(g)),
                   "success_rate": round(float((g.execution_status == "success").mean()), 3)}
            for lang, g in df.groupby("language")
        }
        return {
            "total": int(len(df)),
            "success_rate": round(float((df.execution_status == "success").mean()), 3),
            "avg_latency_ms": round(float(df.latency_ms.mean()), 2),
            "by_language": by_language,
            "by_intent": {k: int(v) for k, v in df.detected_intent.value_counts().items()},
        }
