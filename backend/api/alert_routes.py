from __future__ import annotations

from flask import Blueprint, jsonify, request

from backend.api import services
from backend.utils import validators as v

bp = Blueprint("alerts", __name__)


@bp.get("/alerts")
def alerts():
    s = services()
    s.simulation.current()
    lang = v.language(request.args.get("lang"), s.settings.get().language)
    return jsonify(items=s.alerts.listing(lang, v.int_arg("limit", 50, 1, 200)))
