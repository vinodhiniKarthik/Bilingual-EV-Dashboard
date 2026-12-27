"""Entry point: Flask application factory and page routes."""
from __future__ import annotations

from flask import Flask, jsonify, render_template, request
from werkzeug.exceptions import HTTPException

from backend.api import register_blueprints
from backend.container import build_container
from backend.utils.logger import get_logger
from config import BASE_DIR, Config

log = get_logger("app")

PAGES = {
    "/": ("index.html", "home"),
    "/dashboard": ("dashboard.html", "dashboard"),
    "/voice": ("voice_assistant.html", "voice"),
    "/analytics": ("analytics.html", "analytics"),
    "/controls": ("controls.html", "controls"),
    "/alerts": ("alerts.html", "alerts"),
    "/history": ("command_history.html", "history"),
    "/settings": ("settings.html", "settings"),
    "/voice-check": ("voice_check.html", "voicecheck"),
}


def create_app(overrides: dict | None = None) -> Flask:
    app = Flask(
        __name__,
        template_folder=str(BASE_DIR / "frontend" / "templates"),
        static_folder=str(BASE_DIR / "frontend" / "static"),
    )
    app.config.from_object(Config)
    app.config.update(overrides or {})
    app.json.ensure_ascii = False
    app.extensions["ev"] = build_container(app.config)
    register_blueprints(app)

    for path, (template, page) in PAGES.items():
        app.add_url_rule(
            path,
            endpoint=f"page_{page}",
            view_func=lambda t=template, p=page: render_template(
                t, page=p, strings=app.extensions["ev"].localization.bundles
            ),
        )

    @app.before_request
    def require_json_for_writes():
        # A cross-site HTML form cannot send application/json, so this blocks simple CSRF.
        if request.path.startswith("/api/") and request.method in {"POST", "PUT", "DELETE"}:
            if not request.is_json:
                return jsonify(error="Content-Type must be application/json"), 415
        return None

    @app.after_request
    def security_headers(response):
        response.headers["Content-Security-Policy"] = (
            "default-src 'self'; img-src 'self' data:; style-src 'self' 'unsafe-inline'; "
            "object-src 'none'; frame-ancestors 'none'; base-uri 'self'"
        )
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["Referrer-Policy"] = "no-referrer"
        response.headers["Permissions-Policy"] = "microphone=(self), camera=(), geolocation=()"
        return response

    @app.errorhandler(Exception)
    def handle_error(error):
        if isinstance(error, HTTPException):
            if request.path.startswith("/api/"):
                return jsonify(error=error.description), error.code
            return error
        log.exception("Unhandled error on %s", request.path)
        return jsonify(error="Internal server error"), 500

    return app


if __name__ == "__main__":
    application = create_app()
    application.run(host=Config.HOST, port=Config.PORT, debug=Config.DEBUG)
