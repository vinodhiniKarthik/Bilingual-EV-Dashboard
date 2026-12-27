"""Normalise -> detect language -> extract concepts -> classify intent."""
from __future__ import annotations

from backend.core import entity_extractor, intent_classifier, language_detector, speech_processor
from backend.models.voice_command import NLPResult


def analyze(text: str, fallback_language: str = "en") -> NLPResult:
    normalized = speech_processor.normalize(text)
    found = entity_extractor.concepts(normalized)
    intent, confidence, scores = intent_classifier.classify(found, speech_processor.is_question(text))
    return NLPResult(
        text=text,
        normalized=normalized,
        language=language_detector.detect(normalized, fallback_language),
        intent=intent,
        confidence=confidence,
        concepts=found,
        entities=entity_extractor.entities(found),
        scores=scores,
    )
