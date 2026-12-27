"""Rule-based intent classifier: weighted concept patterns.

This is deliberately not a trained model. Each rule lists the concepts that must
all be present; the highest-scoring intent wins and a tie is treated as unknown.
"""
from __future__ import annotations

from backend.utils.constants import Intent

RULES: dict[str, tuple[tuple[frozenset, float], ...]] = {}


def _rule(intent: str, weight: float, *names: str) -> None:
    RULES[intent] = RULES.get(intent, ()) + ((frozenset(names), weight),)


_rule(Intent.GET_BATTERY_STATUS, 2.0, "battery")
_rule(Intent.GET_BATTERY_STATUS, 2.6, "battery", "percent")
_rule(Intent.GET_BATTERY_STATUS, 2.6, "battery", "status")
_rule(Intent.GET_RANGE, 3.0, "range")
_rule(Intent.GET_SPEED, 3.0, "speed")
_rule(Intent.GET_TEMPERATURE, 3.2, "temperature")
_rule(Intent.GET_VEHICLE_STATUS, 2.2, "vehicle", "status")
_rule(Intent.GET_VEHICLE_STATUS, 1.0, "status")
_rule(Intent.GET_VEHICLE_STATUS, 2.2, "vehicle", "howis")
_rule(Intent.TURN_LIGHTS_ON, 4.0, "lights", "on")
_rule(Intent.TURN_LIGHTS_OFF, 4.0, "lights", "off")
_rule(Intent.GET_BATTERY_ANALYTICS, 3.5, "analytics")
_rule(Intent.GET_BATTERY_ANALYTICS, 4.0, "battery", "analytics")
_rule(Intent.SET_MODE_ECO, 3.8, "eco")
_rule(Intent.SET_MODE_NORMAL, 3.8, "normal", "mode")
_rule(Intent.SET_MODE_SPORT, 3.8, "sport")
_rule(Intent.GET_ALERTS, 3.6, "alerts")
_rule(Intent.HELP, 3.0, "help")

# Intents that change vehicle state are never executed from a negated sentence.
ACTIONS = {Intent.TURN_LIGHTS_ON, Intent.TURN_LIGHTS_OFF, Intent.SET_MODE_ECO,
           Intent.SET_MODE_NORMAL, Intent.SET_MODE_SPORT}


def score(found: list[str]) -> dict[str, float]:
    present = set(found)
    scores = {}
    for intent, rules in RULES.items():
        best = max((w for needed, w in rules if needed <= present), default=0.0)
        if best:
            scores[intent] = best
    return scores


def classify(found: list[str], question: bool = False) -> tuple[str, float, dict]:
    present = set(found)
    scores = score(found)
    if "lights" in present:
        if question:  # "Are the lights on?" asks for status, it must not switch anything
            return Intent.GET_VEHICLE_STATUS, 0.8, scores
        if {"on", "off"} <= present:
            return Intent.UNKNOWN, 0.0, scores
    if not scores:
        return Intent.UNKNOWN, 0.0, scores
    ranked = sorted(scores.items(), key=lambda kv: kv[1], reverse=True)
    top, top_score = ranked[0]
    second = ranked[1][1] if len(ranked) > 1 else 0.0
    if top_score == second:
        return Intent.UNKNOWN, 0.0, scores
    if "negation" in present and top in ACTIONS:
        return Intent.UNKNOWN, 0.0, scores
    # Rule-match score, not a calibrated probability: strength of the win over the runner-up
    confidence = round(min(0.99, 0.55 + 0.45 * (top_score - second) / top_score), 2)
    return top, confidence, scores
