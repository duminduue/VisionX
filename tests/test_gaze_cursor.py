"""Unit tests for gaze cursor behavior."""

from app.eye_tracking.calibration import CalibrationProfile
from app.eye_tracking.calibrated_mapper import CalibratedGazeMapper
from app.eye_tracking.gaze_cursor import GazeCursor


def build_cursor():
    mapper = CalibratedGazeMapper(
        CalibrationProfile(0.0, 1.0, 0.0, 1.0), 1000, 800
    )
    return GazeCursor(mapper)


def test_update_returns_screen_point():
    cursor = build_cursor()
    point = cursor.update(0.5, 0.5)
    assert point is not None
    assert 0 <= point.x < 1000
    assert 0 <= point.y < 800


def test_disabled_cursor_returns_none():
    cursor = build_cursor()
    cursor.deactivate()
    assert cursor.update(0.5, 0.5) is None


def test_activate_enables_updates():
    cursor = build_cursor()
    cursor.deactivate()
    cursor.activate()
    assert cursor.enabled
    assert cursor.update(0.5, 0.5) is not None


def test_deactivate_resets_smoothing_state():
    cursor = build_cursor()
    cursor.update(0.2, 0.2)
    cursor.deactivate()
    cursor.activate()
    point = cursor.update(0.8, 0.8)
    assert point is not None
    assert point.x > 500
