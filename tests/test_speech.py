"""The online voice is replaced by a fake here: tests never call the network."""
import pytest

from backend.services import speech_service


@pytest.fixture
def tamil_id(client):
    return client.post("/api/voice/command", json={"text": "பேட்டரி நிலை என்ன?"}).json["id"]


def test_returns_audio_for_a_stored_tamil_reply(client, tamil_id, monkeypatch):
    monkeypatch.setattr(speech_service, "tamil_mp3", lambda text: b"ID3fake")
    response = client.get(f"/api/tts/{tamil_id}")
    assert response.status_code == 200 and response.mimetype == "audio/mpeg"


def test_offline_service_gives_503(client, tamil_id, monkeypatch):
    def offline(text):
        raise OSError("no network")
    monkeypatch.setattr(speech_service, "tamil_mp3", offline)
    assert client.get(f"/api/tts/{tamil_id}").status_code == 503


def test_can_be_turned_off(client, tamil_id):
    client.put("/api/settings", json={"online_tamil_voice": False})
    assert client.get(f"/api/tts/{tamil_id}").status_code == 403


def test_english_and_missing_replies_are_not_sent_out(client):
    english = client.post("/api/voice/command", json={"text": "help"}).json["id"]
    assert client.get(f"/api/tts/{english}").status_code == 404
    assert client.get("/api/tts/99999").status_code == 404
