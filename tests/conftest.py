"""Shared fixtures: every test gets its own database and a frozen wall clock."""
import pytest

from app import create_app


@pytest.fixture
def app(tmp_path):
    application = create_app({"TESTING": True, "DB_PATH": str(tmp_path / "test.db"), "TIME_SCALE": 30})
    simulation = application.extensions["ev"].simulation
    simulation.clock = lambda: simulation._last  # time only moves when a test calls advance()
    return application


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def services(app):
    return app.extensions["ev"]
