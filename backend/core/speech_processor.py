"""Cleans a speech transcript (or typed text) before analysis."""
from __future__ import annotations

import re
import unicodedata

_PUNCT = re.compile(r"[?!.,;:\"“”()\[\]{}…|/\\-]+")
_APOSTROPHE = re.compile(r"[’']")
_SPACES = re.compile(r"\s+")
# Invisible characters that some keyboards and recognisers insert into Tamil text
_INVISIBLE = dict.fromkeys(map(ord, "\u200b\u200c\u200d\ufeff"), None)


def normalize(text: str) -> str:
    text = unicodedata.normalize("NFC", text).translate(_INVISIBLE).lower()
    text = _APOSTROPHE.sub("", text)
    return _SPACES.sub(" ", _PUNCT.sub(" ", text)).strip()


def is_question(raw: str) -> bool:
    words = normalize(raw).split()
    if words[:1] == ["dont"] or words[:2] == ["do", "not"]:
        return False  # a negated instruction, not a question
    if raw.rstrip().endswith("?") and words and words[0] not in {"can", "could", "will", "would"}:
        return True
    return bool(words) and words[0] in {"is", "are", "what", "whats", "did", "do", "does"}
