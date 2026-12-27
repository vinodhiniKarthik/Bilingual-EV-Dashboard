"""Repeatable drive cycles: speed as a function of simulated time."""
from __future__ import annotations

import math

# scenario -> (base speed, swing, period in seconds)
_CYCLES = {
    "normal": (45.0, 18.0, 240.0),
    "highway": (96.0, 14.0, 420.0),
    "low_battery": (38.0, 12.0, 200.0),
    "overheating": (78.0, 20.0, 180.0),
    "stopped": (0.0, 0.0, 1.0),
}


def target_speed(scenario: str, elapsed_s: float, max_speed: float) -> float:
    base, swing, period = _CYCLES[scenario]
    if base == 0:
        return 0.0
    phase = 2 * math.pi * elapsed_s / period
    speed = base + swing * math.sin(phase) + 0.35 * swing * math.sin(3.1 * phase + 1.0)
    return max(0.0, min(speed, max_speed))


def approach(current: float, target: float, dt: float, rate_kmh_s: float = 4.0) -> float:
    """Limit acceleration and braking so speed changes look physical."""
    step = rate_kmh_s * dt
    return current + max(-step, min(step, target - current))
