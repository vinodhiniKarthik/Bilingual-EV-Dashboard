from __future__ import annotations

from flask import Blueprint, jsonify, request

from backend.api import services
from backend.utils import validators as v

bp = Blueprint("vehicle", __name__)


@bp.get("/dashboard")
def dashboard():
    s = services()
    lang = v.language(request.args.get("lang"), s.settings.get().language)
    return jsonify(vehicle=s.vehicle.status(), battery=s.battery.status().to_dict(),
                   alerts=s.alerts.active(lang))


@bp.get("/vehicle/status")
def status():
    return jsonify(services().vehicle.status())


@bp.post("/vehicle/headlights")
def headlights():
    return jsonify(services().vehicle.set_headlights(v.json_body().get("on")))


@bp.post("/vehicle/mode")
def mode():
    return jsonify(services().vehicle.set_drive_mode(v.json_body().get("mode")))


@bp.post("/simulation/start")
def start():
    return jsonify(services().vehicle.start())


@bp.post("/simulation/stop")
def stop():
    return jsonify(services().vehicle.stop())


@bp.post("/simulation/reset")
def reset():
    return jsonify(services().vehicle.reset(v.json_body().get("scenario", "normal")))
