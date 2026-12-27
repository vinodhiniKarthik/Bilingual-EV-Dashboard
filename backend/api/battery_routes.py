from __future__ import annotations

from flask import Blueprint, jsonify

from backend.api import services
from backend.utils import validators as v

bp = Blueprint("battery", __name__)


@bp.get("/battery/status")
def status():
    return jsonify(services().battery.status().to_dict())


@bp.get("/battery/history")
def history():
    return jsonify(items=services().battery.history(v.int_arg("limit", 300, 1, 2000)))
