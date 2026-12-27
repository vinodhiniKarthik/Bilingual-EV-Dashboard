from __future__ import annotations

from flask import Blueprint, jsonify

from backend.api import services

bp = Blueprint("analytics", __name__)


@bp.get("/analytics")
def analytics():
    s = services()
    s.vehicle.status()
    return jsonify(battery=s.analytics.battery(s.simulation.session_id), voice=s.analytics.voice())
