"""Battery energy, range and temperature model (simplified and illustrative)."""
from __future__ import annotations

import math

from backend.utils.constants import BATTERY_CAPACITY_KWH, DRIVE_MODES

AUX_KW = 0.4        # electronics
HEADLIGHT_KW = 0.12
AMBIENT_C = 30.0


def efficiency(mode: str, speed_kmh: float) -> float:
    """km per kWh: the mode's nominal value, reduced by aerodynamic drag above 50 km/h."""
    nominal = DRIVE_MODES[mode]["efficiency"]
    excess = max(0.0, speed_kmh - 50.0)
    return nominal / (1.0 + (excess / 90.0) ** 2)


def power_kw(mode: str, speed_kmh: float, headlights: bool) -> float:
    traction = speed_kmh / efficiency(mode, speed_kmh) if speed_kmh > 0 else 0.0
    return traction + AUX_KW + (HEADLIGHT_KW if headlights else 0.0)


def drain_percent(power: float, dt_s: float) -> float:
    return power * (dt_s / 3600.0) / BATTERY_CAPACITY_KWH * 100.0


def estimated_range_km(percentage: float, km_per_kwh: float) -> float:
    """Estimated Range = Remaining Battery (kWh) x Efficiency (km/kWh)."""
    return max(0.0, percentage) / 100.0 * BATTERY_CAPACITY_KWH * km_per_kwh


def next_temperature(current: float, power: float, scenario: str, dt_s: float) -> float:
    """First-order approach to an equilibrium that rises with power draw."""
    equilibrium = AMBIENT_C + 0.55 * power + (22.0 if scenario == "overheating" else 0.0)
    return equilibrium + (current - equilibrium) * math.exp(-dt_s / 420.0)
