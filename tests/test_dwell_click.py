"""Tests for dwell-to-click timing and cursor tolerance."""

from app.eye_tracking.dwell_click import DwellClick


class FakeClock:
    def __init__(self):
        self.now = 0.0

    def __call__(self):
        return self.now

    def advance(self, seconds):
        self.now += seconds


def test_click_triggers_after_dwell_duration():
    clock = FakeClock()
    dwell = DwellClick(dwell_seconds=1.0, clock=clock)
    assert not dwell.update(100, 100)
    clock.advance(0.9)
    assert not dwell.update(100, 100)
    clock.advance(0.1)
    assert dwell.update(100, 100)


def test_click_triggers_only_once_until_reset_or_move():
    clock = FakeClock()
    dwell = DwellClick(dwell_seconds=0.5, clock=clock)
    dwell.update(20, 20)
    clock.advance(0.5)
    assert dwell.update(20, 20)
    clock.advance(1.0)
    assert not dwell.update(20, 20)


def test_cursor_motion_outside_radius_restarts_dwell():
    clock = FakeClock()
    dwell = DwellClick(dwell_seconds=1.0, radius_pixels=10, clock=clock)
    dwell.update(0, 0)
    clock.advance(0.8)
    assert not dwell.update(20, 0)
    clock.advance(0.3)
    assert not dwell.update(20, 0)
    clock.advance(0.7)
    assert dwell.update(20, 0)


def test_reset_allows_new_dwell():
    clock = FakeClock()
    dwell = DwellClick(dwell_seconds=0.5, clock=clock)
    dwell.update(1, 1)
    clock.advance(0.5)
    assert dwell.update(1, 1)
    dwell.reset()
    assert not dwell.update(1, 1)


def test_invalid_configuration_rejected():
    import pytest

    with pytest.raises(ValueError):
        DwellClick(dwell_seconds=0)
    with pytest.raises(ValueError):
        DwellClick(radius_pixels=-1)
