"""Tests for personalized gaze-to-screen mapping."""

import pytest

from app.eye_tracking.calibration import CalibrationProfile
from app.eye_tracking.calibrated_mapper import CalibratedGazeMapper


@pytest.fixture
def mapper():
    return CalibratedGazeMapper(
        CalibrationProfile(0.2, 0.8, 0.25, 0.75), 1000, 800
    )


def test_maps_calibrated_minimum_to_top_left(mapper):
    point = mapper.map(0.2, 0.25)
    assert (point.x, point.y) == (0, 0)


def test_maps_calibrated_maximum_to_bottom_right(mapper):
    point = mapper.map(0.8, 0.75)
    assert (point.x, point.y) == (999, 799)


def test_maps_calibrated_center_to_screen_center(mapper):
    point = mapper.map(0.5, 0.5)
    # 799 * 0.5 = 399.5; round() resolves this to pixel 400.
    assert (point.x, point.y) == (499, 400)


def test_clamps_gaze_outside_calibrated_range(mapper):
    assert mapper.map(0.0, 0.0).x == 0
    assert mapper.map(1.0, 1.0).y == 799


def test_rejects_invalid_gaze_values(mapper):
    with pytest.raises(ValueError):
        mapper.map(-0.1, 0.5)


def test_rejects_invalid_profile():
    with pytest.raises(ValueError):
        CalibratedGazeMapper(CalibrationProfile(0.5, 0.5, 0.1, 0.9), 800, 600)
