import pytest

from backend.utils.validators import ValidationError


def test_controls(services):
    vehicle = services.vehicle
    assert vehicle.set_headlights(True)["headlights_on"]
    assert vehicle.set_drive_mode("eco")["drive_mode"] == "eco"
    parked = vehicle.stop()
    assert parked["status"] == "parked" and parked["speed_kmh"] == 0


@pytest.mark.parametrize("call", [
    lambda v: v.set_headlights("yes"), lambda v: v.set_drive_mode("ludicrous"), lambda v: v.reset("flying"),
])
def test_invalid_input_is_refused(services, call):
    with pytest.raises(ValidationError):
        call(services.vehicle)
