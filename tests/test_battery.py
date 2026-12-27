import pytest

from simulation import battery_simulator as battery


def test_range_formula_matches_documented_example():
    # 15 kWh of a 30 kWh pack (50 %) at 6 km/kWh = 90 km
    assert battery.estimated_range_km(50, 6) == pytest.approx(90)


def test_high_speed_reduces_efficiency():
    assert battery.efficiency("normal", 110) < battery.efficiency("normal", 45)
    assert battery.efficiency("eco", 45) > battery.efficiency("sport", 45)


def test_headlights_add_load():
    assert battery.power_kw("normal", 40, True) > battery.power_kw("normal", 40, False)


def test_status_is_marked_as_simulated_estimate(services):
    data = services.battery.status().to_dict()
    assert data["is_estimate"] and data["source"] == "simulation"
