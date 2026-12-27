"""Detects Tamil vs English from the Unicode script of the text."""
from __future__ import annotations


def tamil_ratio(text: str) -> float:
    letters = [c for c in text if c.isalpha() or "\u0b80" <= c <= "\u0bff"]
    if not letters:
        return 0.0
    return sum("\u0b80" <= c <= "\u0bff" for c in letters) / len(letters)


def detect(text: str, fallback: str = "en") -> str:
    if not any(c.isalpha() or "\u0b80" <= c <= "\u0bff" for c in text):
        return fallback
    # Code-mixed speech such as "பேட்டரி level" is answered in Tamil.
    return "ta" if tamil_ratio(text) >= 0.3 else "en"
