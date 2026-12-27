import json
from pathlib import Path

import pytest

from backend.core import language_detector, nlp_engine, speech_processor
from backend.utils.constants import Intent

DATA = Path(__file__).parent / "data" / "dev_commands.jsonl"
CASES = [json.loads(line) for line in DATA.read_text(encoding="utf-8").splitlines()]


@pytest.mark.parametrize("case", CASES, ids=[c["text"] for c in CASES])
def test_development_commands(case):
    assert nlp_engine.analyze(case["text"]).intent == case["intent"]


def test_language_detection():
    assert language_detector.detect("battery level") == "en"
    assert language_detector.detect("பேட்டரி நிலை") == "ta"
    assert language_detector.detect("123", fallback="ta") == "ta"


def test_normalisation_removes_punctuation_and_invisible_marks():
    assert speech_processor.normalize("  What's   the\u200c RANGE?! ") == "whats the range"


@pytest.mark.parametrize("text", [
    "", "open the sunroof", "turn the lights on and off", "do not switch off the lights",
    "விளக்குகளை இயக்க வேண்டாம்", "__import__('os').system('ls')", "'; DROP TABLE alerts; --",
])
def test_unsafe_or_unclear_input_is_never_an_action(text):
    result = nlp_engine.analyze(text)
    assert not result.intent.startswith(("TURN_", "SET_"))


def test_entities():
    result = nlp_engine.analyze("turn off the headlights")
    assert result.entities == {"subject": "lights", "state": "off"}
    assert result.intent == Intent.TURN_LIGHTS_OFF
