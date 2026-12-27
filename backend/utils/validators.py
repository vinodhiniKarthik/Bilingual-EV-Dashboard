"""Input validation for API requests."""
from __future__ import annotations

from flask import request

from backend.utils.constants import LANGUAGES, MAX_COMMAND_LENGTH


class ValidationError(ValueError):
    pass


def json_body() -> dict:
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        raise ValidationError("Request body must be a JSON object")
    return data


def command_text(data: dict) -> str:
    text = data.get("text")
    if not isinstance(text, str) or not text.strip():
        raise ValidationError("'text' must be a non-empty string")
    if len(text) > MAX_COMMAND_LENGTH:
        raise ValidationError(f"'text' must be at most {MAX_COMMAND_LENGTH} characters")
    return text.strip()


def language(value, default: str = "en") -> str:
    value = value or default
    if value not in LANGUAGES:
        raise ValidationError(f"'language' must be one of {', '.join(LANGUAGES)}")
    return value


def int_arg(name: str, default: int, low: int, high: int) -> int:
    raw = request.args.get(name, default)
    try:
        value = int(raw)
    except (TypeError, ValueError) as exc:
        raise ValidationError(f"'{name}' must be an integer") from exc
    return max(low, min(high, value))
