from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class AlertRule:
    code: str
    severity: str  # info | warning | critical
