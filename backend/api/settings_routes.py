from __future__ import annotations

from flask import Blueprint, jsonify

from backend.api import services
from backend.utils import validators as v

bp = Blueprint("settings", __name__)


@bp.get("/settings")
def get_settings():
    return jsonify(services().settings.get().to_dict())


@bp.put("/settings")
def put_settings():
    return jsonify(services().settings.update(v.json_body()).to_dict())
