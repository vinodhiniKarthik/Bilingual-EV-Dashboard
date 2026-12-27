import pytest


@pytest.mark.parametrize("text,language,fragment", [
    ("What is the battery level?", "en", "78 percent"),
    ("எனது பேட்டரி நிலை என்ன?", "ta", "78 சதவீதம்"),
])
def test_reply_follows_the_spoken_language(services, text, language, fragment):
    result = services.voice.process(text)
    assert result["language"] == language and fragment in result["response"]


def test_command_changes_vehicle_and_is_recorded(services):
    services.voice.process("விளக்குகளை இயக்கு", source="speech")
    assert services.vehicle.status()["headlights_on"] is True
    row = services.commands.recent(1)[0]
    assert (row["detected_intent"], row["execution_status"], row["source"]) == ("TURN_LIGHTS_ON", "success", "speech")


def test_unknown_command_is_rejected_and_raises_info_alert(services):
    assert services.voice.process("make me a sandwich")["status"] == "rejected"
    assert services.alerts.listing("en")[0]["code"] == "UNKNOWN_COMMAND"


def test_long_digit_sequences_are_masked(services):
    services.voice.process("call 9876543210")
    assert "9876543210" not in services.commands.recent(1)[0]["recognized_text"]


def test_handler_failure_is_reported(services, monkeypatch):
    def boom():
        raise RuntimeError("x")
    monkeypatch.setitem(services.voice.executor._handlers, "GET_SPEED", boom)
    assert services.voice.process("show speed")["status"] == "failed"
