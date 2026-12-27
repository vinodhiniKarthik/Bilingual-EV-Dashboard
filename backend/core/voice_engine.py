"""Full command pipeline: understand, validate, execute, respond, record."""
from __future__ import annotations

import time

from backend.core import nlp_engine, response_generator
from backend.database.repositories.command_repository import CommandRepository
from backend.services.alert_service import UNKNOWN_COMMAND, AlertService
from backend.services.command_service import CommandService
from backend.services.localization_service import LocalizationService
from backend.utils.constants import Intent
from backend.utils.logger import get_logger

log = get_logger("voice")


class VoiceEngine:
    def __init__(self, executor: CommandService, history: CommandRepository,
                 alerts: AlertService, localization: LocalizationService):
        self.executor, self.history = executor, history
        self.alerts, self.localization = alerts, localization

    def process(self, text: str, language: str = "en", source: str = "typed") -> dict:
        started = time.perf_counter()
        nlp = nlp_engine.analyze(text, fallback_language=language)
        data, status = None, "rejected"
        if nlp.intent != Intent.UNKNOWN:
            try:
                data = self.executor.execute(nlp.intent)
                status = "success" if data is not None else "rejected"
            except Exception:  # keep the voice loop alive and record the failure
                log.exception("Command failed: %s", nlp.intent)
                status = "failed"
        else:
            self.alerts.event(UNKNOWN_COMMAND)
        reply = response_generator.generate(self.localization, nlp.language, nlp.intent, data)
        latency = round((time.perf_counter() - started) * 1000, 2)
        command_id = self.history.add(text, nlp.language, nlp.intent, nlp.confidence, status, reply, latency, source)
        return {**nlp.to_dict(), "id": command_id, "status": status, "response": reply,
                "data": data, "latency_ms": latency}
