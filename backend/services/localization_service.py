"""Loads en.json / ta.json and formats strings."""
from __future__ import annotations

import json
from pathlib import Path

from backend.utils.constants import LANGUAGES

ROOT = Path(__file__).resolve().parents[2] / "localization"


class LocalizationService:
    def __init__(self, root: Path = ROOT):
        self.bundles = {
            lang: json.loads((root / f"{lang}.json").read_text(encoding="utf-8"))
            for lang in LANGUAGES
        }

    def t(self, language: str, key: str, **values) -> str:
        template = self.bundles.get(language, self.bundles["en"]).get(key)
        if template is None:
            template = self.bundles["en"].get(key, key)
        return template.format(**values) if values else template
