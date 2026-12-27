from __future__ import annotations

from flask import Blueprint, Response, jsonify

from backend.api import services
from backend.services import speech_service
from backend.utils.logger import get_logger

bp = Blueprint("speech", __name__)
log = get_logger("speech")


@bp.get("/tts/<int:command_id>")
def tamil_reply(command_id: int):
    """Audio for a stored Tamil reply. Taking an id (not text) stops misuse as an open proxy."""
    s = services()
    if not s.settings.get().online_tamil_voice:
        return jsonify(error="Online Tamil voice is turned off"), 403
    row = s.commands.get(command_id)
    if row is None or row["language"] != "ta":
        return jsonify(error="No Tamil reply with this id"), 404
    try:
        audio = speech_service.tamil_mp3(row["response"])
    except Exception:
        log.exception("Online speech failed")
        return jsonify(error="Online speech service is unavailable"), 503
    return Response(audio, mimetype="audio/mpeg")
