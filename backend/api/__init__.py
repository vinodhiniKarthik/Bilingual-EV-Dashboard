"""REST blueprints."""
from __future__ import annotations

from flask import Flask, current_app, jsonify

from backend.utils.validators import ValidationError


def services():
    return current_app.extensions["ev"]


def register_blueprints(app: Flask) -> None:
    from backend.api import (alert_routes, analytics_routes, battery_routes,
                             settings_routes, speech_routes,
                             vehicle_routes, voice_routes)

    for module in (voice_routes, vehicle_routes, battery_routes,
                   analytics_routes, alert_routes, settings_routes, speech_routes):
        app.register_blueprint(module.bp, url_prefix="/api")

    @app.errorhandler(ValidationError)
    def invalid(error):
        return jsonify(error=str(error)), 400
