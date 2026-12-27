from simulation import vehicle_simulator


def run(scenario, seconds, **changes):
    state = vehicle_simulator.scenario_state(scenario)
    for key, value in changes.items():
        setattr(state, key, value)
    for _ in range(int(seconds / 5)):
        vehicle_simulator.step(state)
    return state


def test_runs_are_reproducible():
    assert run("normal", 900) == run("normal", 900)


def test_highway_uses_more_energy_than_normal():
    used = lambda s: vehicle_simulator.scenario_state(s).battery_percentage - run(s, 900).battery_percentage
    assert used("highway") > used("normal")


def test_parked_vehicle_keeps_its_charge():
    assert run("normal", 600, running=False).battery_percentage == 78


def test_battery_never_goes_negative():
    state = run("highway", 3600, battery_percentage=0.5)
    assert state.battery_percentage == 0 and state.status == "depleted"


def test_telemetry_is_stored(services):
    services.simulation.advance(300)
    assert len(services.battery.history()) == 11  # initial sample + one per 30 s
