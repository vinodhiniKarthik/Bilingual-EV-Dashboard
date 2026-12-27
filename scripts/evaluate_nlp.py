"""Measure intent accuracy on the labelled text sets.  Usage: python scripts/evaluate_nlp.py"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from backend.core import nlp_engine  # noqa: E402


def evaluate(path: Path) -> tuple[dict, list]:
    stats, misses = {}, []
    for line in path.read_text(encoding="utf-8").splitlines():
        row = json.loads(line)
        result = nlp_engine.analyze(row["text"])
        bucket = stats.setdefault(result.language, [0, 0])
        bucket[0] += result.intent == row["intent"]
        bucket[1] += 1
        if result.intent != row["intent"]:
            misses.append((row["text"], row["intent"], result.intent))
    return stats, misses


if __name__ == "__main__":
    for name in ("dev_commands", "holdout_commands"):
        stats, misses = evaluate(ROOT / "tests" / "data" / f"{name}.jsonl")
        total = [sum(x) for x in zip(*stats.values())]
        print(f"\n{name}: {total[0]}/{total[1]} = {total[0] / total[1]:.1%}")
        for lang, (ok, n) in sorted(stats.items()):
            print(f"  {lang}: {ok}/{n} = {ok / n:.1%}")
        for text, want, got in misses:
            print(f"  miss: {text!r} expected {want}, got {got}")
