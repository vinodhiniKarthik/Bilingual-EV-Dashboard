from __future__ import annotations

from flask import Blueprint, jsonify

from backend.api import services
from backend.services.alert_service import VOICE_ERROR
from backend.utils import validators as v

bp = Blueprint("voice", __name__)


@bp.post("/voice/command")
def command():
    data = v.json_body()
    source = data.get("source") if data.get("source") in ("speech", "typed") else "typed"
    return jsonify(services().voice.process(v.command_text(data), v.language(data.get("language")), source))


@bp.post("/voice/error")
def recognition_error():
    services().alerts.event(VOICE_ERROR)
    return jsonify(ok=True)


@bp.get("/voice/history")
def history():
    return jsonify(items=services().commands.recent(v.int_arg("limit", 50, 1, 500)))


@bp.delete("/voice/history")
def clear_history():
    services().commands.clear()
    return jsonify(ok=True)
