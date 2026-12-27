"""Every translation key used by a page or script must exist in both languages."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_used_keys_exist_in_both_languages():
    bundles = [json.loads((ROOT / "localization" / f"{lang}.json").read_text(encoding="utf-8")) for lang in ("en", "ta")]
    assert set(bundles[0]) == set(bundles[1])
    used = set()
    for path in [*(ROOT / "frontend/templates").glob("*.html"), *(ROOT / "frontend/static/js").glob("*.js")]:
        text = path.read_text(encoding="utf-8")
        used |= set(re.findall(r'data-i18n(?:-label|-placeholder)?="([a-z]+\.[A-Za-z0-9_.-]+)"', text))
        used |= set(re.findall(r'EV\.t\("([a-z]+\.[A-Za-z0-9_.-]+)"\)', text))
    used = {key for key in used if "{" not in key and not key.endswith(".")}
    assert not used - set(bundles[0])
