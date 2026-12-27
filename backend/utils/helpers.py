"""Small pure functions."""
from __future__ import annotations

import re
from datetime import datetime, timezone

_LONG_DIGITS = re.compile(r"\d{6,}")


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def clamp(value: float, low: float, high: float) -> float:
    return max(low, min(high, value))


def mask_sensitive(text: str) -> str:
    """Hide long digit runs (phone or card numbers) before text is stored."""
    return _LONG_DIGITS.sub("••••••", text)
