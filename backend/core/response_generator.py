"""Builds the spoken/written reply in Tamil or English."""
from __future__ import annotations

from backend.services.localization_service import LocalizationService
from backend.utils.constants import Intent


def generate(loc: LocalizationService, lang: str, intent: str, data: dict | None) -> str:
    def say(key: str, **kw) -> str:
        return loc.t(lang, f"reply.{key}", **kw)

    if intent == Intent.UNKNOWN or data is None:
        return say("unknown")
    if intent == Intent.GET_BATTERY_STATUS:
        return say("battery", pct=round(data["percentage"]), km=round(data["estimated_range_km"]))
    if intent == Intent.GET_RANGE:
        return say("range", km=round(data["estimated_range_km"]), pct=round(data["percentage"]))
    if intent == Intent.GET_SPEED:
        return say("speed", speed=round(data["speed_kmh"]))
    if intent == Intent.GET_TEMPERATURE:
        return say("temperature", temp=round(data["temperature_c"]))
    if intent == Intent.GET_VEHICLE_STATUS:
        return say("status",
                   state=loc.t(lang, f"state.{data['status']}"),
                   lights=loc.t(lang, "state.on" if data["headlights_on"] else "state.off"),
                   pct=round(data["battery_percentage"]),
                   speed=round(data["speed_kmh"]))
    if intent == Intent.TURN_LIGHTS_ON:
        return say("lights_on")
    if intent == Intent.TURN_LIGHTS_OFF:
        return say("lights_off")
    if intent in (Intent.SET_MODE_ECO, Intent.SET_MODE_NORMAL, Intent.SET_MODE_SPORT):
        return say("mode", mode=loc.t(lang, f"mode.{data['drive_mode']}"))
    if intent == Intent.GET_BATTERY_ANALYTICS:
        return say("analytics", km=data["distance_km"], kwh=data["energy_used_kwh"])
    if intent == Intent.GET_ALERTS:
        alerts = data["alerts"]
        if not alerts:
            return say("no_alerts")
        names = ". ".join(loc.t(lang, f"alert.{a['code']}") for a in alerts)
        return say("alerts", count=len(alerts), names=names)
    if intent == Intent.HELP:
        return say("help")
    return say("unknown")
