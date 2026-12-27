"""Raises an alert when a condition starts and resolves it when the condition ends."""
from __future__ import annotations

from backend.database.repositories.alert_repository import AlertRepository
from backend.database.repositories.settings_repository import SettingsRepository
from backend.models.alert import AlertRule
from backend.models.vehicle import VehicleState
from backend.services.localization_service import LocalizationService

LOW = AlertRule("LOW_BATTERY", "warning")
CRITICAL = AlertRule("CRITICAL_BATTERY", "critical")
HOT = AlertRule("HIGH_TEMPERATURE", "critical")
UNKNOWN_COMMAND = AlertRule("UNKNOWN_COMMAND", "info")
VOICE_ERROR = AlertRule("VOICE_INPUT_ERROR", "info")


class AlertService:
    def __init__(self, repo: AlertRepository, settings: SettingsRepository,
                 localization: LocalizationService):
        self.repo, self.settings, self.localization = repo, settings, localization

    def evaluate(self, state: VehicleState) -> None:
        cfg = self.settings.get()
        battery = state.battery_percentage
        conditions = (
            (CRITICAL, battery < cfg.critical_battery_threshold, battery),
            (LOW, cfg.critical_battery_threshold <= battery < cfg.low_battery_threshold, battery),
            (HOT, state.temperature_c > cfg.high_temperature_limit, state.temperature_c),
        )
        open_codes = self.repo.open_codes()
        for rule, active, value in conditions:
            if active and rule.code not in open_codes:
                self.repo.raise_alert(rule.code, rule.severity, round(value, 1))
            elif not active and rule.code in open_codes:
                self.repo.resolve(rule.code)

    def event(self, rule: AlertRule) -> None:
        self.repo.raise_alert(rule.code, rule.severity, None, transient=True)

    def resolve_all(self) -> None:
        self.repo.resolve_all()

    def listing(self, language: str, limit: int = 50) -> list[dict]:
        rows = self.repo.recent(limit)
        for row in rows:
            row["message"] = self.localization.t(language, f"alert.{row['code']}")
            row["active"] = row["resolved_at"] is None
        return rows

    def active(self, language: str) -> list[dict]:
        if not self.settings.get().alerts_enabled:
            return []
        return [a for a in self.listing(language, 200) if a["active"]]
