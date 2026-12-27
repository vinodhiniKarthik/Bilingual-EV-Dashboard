"""Advances a VehicleState through simulated time."""
from __future__ import annotations

from backend.models.vehicle import VehicleState
from backend.utils.constants import DRIVE_MODES, SCENARIOS
from simulation import battery_simulator as battery
from simulation import driving_simulator as driving

STEP_S = 5.0


def scenario_state(scenario: str) -> VehicleState:
    if scenario not in SCENARIOS:
        raise ValueError(f"Unknown scenario: {scenario}")
    state = VehicleState(scenario=scenario)
    if scenario == "low_battery":
        state.battery_percentage = 21.0
    elif scenario == "overheating":
        state.temperature_c = 41.0
    elif scenario == "highway":
        state.battery_percentage = 64.0
    return state


def step(state: VehicleState, dt_s: float = STEP_S) -> VehicleState:
    if not state.running:
        state.speed_kmh = 0.0
        state.temperature_c = battery.next_temperature(state.temperature_c, 0.0, "stopped", dt_s)
        return state
    state.elapsed_s += dt_s
    limit = DRIVE_MODES[state.drive_mode]["max_speed"]
    target = driving.target_speed(state.scenario, state.elapsed_s, limit)
    if state.battery_percentage <= 0:
        target = 0.0
    state.speed_kmh = driving.approach(state.speed_kmh, target, dt_s)
    power = battery.power_kw(state.drive_mode, state.speed_kmh, state.headlights_on)
    state.battery_percentage = max(0.0, state.battery_percentage - battery.drain_percent(power, dt_s))
    state.temperature_c = battery.next_temperature(state.temperature_c, power, state.scenario, dt_s)
    state.odometer_km += state.speed_kmh * dt_s / 3600.0
    return state
