import pytest

GET_ENDPOINTS = ["/api/dashboard", "/api/vehicle/status", "/api/battery/status", "/api/battery/history",
                 "/api/voice/history", "/api/analytics", "/api/alerts", "/api/settings"]
PAGES = ["/", "/dashboard", "/voice", "/analytics", "/controls", "/alerts", "/history", "/settings", "/voice-check"]


@pytest.mark.parametrize("path", GET_ENDPOINTS + PAGES)
def test_get_routes(client, path):
    assert client.get(path).status_code == 200


def test_voice_command(client):
    response = client.post("/api/voice/command", json={"text": "Show vehicle speed"})
    assert response.status_code == 200 and response.json["intent"] == "GET_SPEED"


@pytest.mark.parametrize("body", [{}, {"text": ""}, {"text": 5}, {"text": "x" * 500},
                                  {"text": "help", "language": "fr"}, []])
def test_voice_command_validation(client, body):
    assert client.post("/api/voice/command", json=body).status_code == 400


def test_form_posts_are_refused(client):
    assert client.post("/api/simulation/stop", data={"a": "b"}).status_code == 415


def test_simulation_endpoints(client):
    assert client.post("/api/simulation/stop", json={}).json["status"] == "parked"
    assert client.post("/api/simulation/start", json={}).json["running"]
    low = client.post("/api/simulation/reset", json={"scenario": "low_battery"}).json
    assert low["battery_percentage"] == 21


def test_settings_round_trip_and_validation(client):
    assert client.put("/api/settings", json={"language": "ta"}).json["language"] == "ta"
    for bad in ({"language": "xx"}, {"speech_rate": 9}, {"voice_enabled": "no"}, {"nope": 1},
                {"critical_battery_threshold": 25}):
        assert client.put("/api/settings", json=bad).status_code == 400


def test_security_headers_and_unknown_route(client):
    assert "default-src 'self'" in client.get("/").headers["Content-Security-Policy"]
    missing = client.get("/api/nothing")
    assert missing.status_code == 404 and "error" in missing.json


def test_history_can_be_deleted(client):
    client.post("/api/voice/command", json={"text": "help"})
    assert client.delete("/api/voice/history", json={}).status_code == 200
    assert client.get("/api/voice/history").json["items"] == []
