def active_codes(services):
    return {a["code"] for a in services.alerts.active("en")}


def test_low_then_critical_battery(services):
    services.simulation.mutate(battery_percentage=15)
    assert active_codes(services) == {"LOW_BATTERY"}
    services.simulation.mutate(battery_percentage=8)
    assert active_codes(services) == {"CRITICAL_BATTERY"}
    services.simulation.mutate(battery_percentage=60)
    assert active_codes(services) == set()


def test_alert_is_not_duplicated(services):
    for _ in range(3):
        services.simulation.mutate(temperature_c=60)
    assert [a["code"] for a in services.alerts.listing("en")].count("HIGH_TEMPERATURE") == 1


def test_threshold_is_configurable(services):
    services.settings.update({"low_battery_threshold": 50})
    services.simulation.mutate(battery_percentage=45)
    assert "LOW_BATTERY" in active_codes(services)


def test_messages_are_localised(services):
    services.simulation.mutate(battery_percentage=15)
    assert "பேட்டரி" in services.alerts.active("ta")[0]["message"]
