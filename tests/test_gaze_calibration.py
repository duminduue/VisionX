"""Unit tests for gaze calibration sample collection."""

import pytest

from app.eye_tracking.calibration import GazeCalibration
from app.eye_tracking.gaze_estimator import GazeDirection


def test_add_samples_and_build_personalized_profile():
    calibration = GazeCalibration()
    calibration.add_sample(0, 0, GazeDirection(0.2, 0.25))
    calibration.add_sample(1, 1, GazeDirection(0.8, 0.75))
    profile = calibration.build_profile()
    assert (profile.min_x, profile.max_x) == (0.2, 0.8)
    assert (profile.min_y, profile.max_y) == (0.25, 0.75)


def test_requires_at_least_two_samples():
    with pytest.raises(ValueError):
        GazeCalibration().build_profile()


def test_rejects_non_normalized_values():
    calibration = GazeCalibration()
    with pytest.raises(ValueError):
        calibration.add_sample(1.2, 0, GazeDirection(0.5, 0.5))


def test_rejects_samples_without_axis_span():
    calibration = GazeCalibration()
    calibration.add_sample(0, 0, GazeDirection(0.5, 0.2))
    calibration.add_sample(1, 1, GazeDirection(0.5, 0.8))
    with pytest.raises(ValueError):
        calibration.build_profile()


def test_clear_removes_samples():
    calibration = GazeCalibration()
    calibration.add_sample(0, 0, GazeDirection(0.2, 0.2))
    calibration.clear()
    assert calibration.samples == ()
