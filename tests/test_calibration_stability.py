"""Stability and repeatability tests for gaze calibration profiles."""

from app.eye_tracking.calibration import GazeCalibration
from app.eye_tracking.gaze_estimator import GazeDirection


def make_profile(samples):
    calibration = GazeCalibration()
    for target_x, target_y, gaze_x, gaze_y in samples:
        calibration.add_sample(target_x, target_y, GazeDirection(gaze_x, gaze_y))
    return calibration.build_profile()


def test_identical_calibration_data_produces_identical_profile():
    samples = [
        (0, 0, 0.15, 0.18),
        (1, 0, 0.85, 0.17),
        (0, 1, 0.16, 0.82),
        (1, 1, 0.84, 0.83),
    ]
    assert make_profile(samples) == make_profile(samples)


def test_profile_bounds_stay_consistent_with_samples():
    samples = [
        (0, 0, 0.12, 0.14),
        (1, 0, 0.88, 0.15),
        (0, 1, 0.13, 0.86),
        (1, 1, 0.87, 0.85),
    ]
    profile = make_profile(samples)
    assert profile.min_x == min(s[2] for s in samples)
    assert profile.max_x == max(s[2] for s in samples)
    assert profile.min_y == min(s[3] for s in samples)
    assert profile.max_y == max(s[3] for s in samples)


def test_profile_spans_both_axes_for_corner_samples():
    profile = make_profile([
        (0, 0, 0.1, 0.1),
        (1, 0, 0.9, 0.1),
        (0, 1, 0.1, 0.9),
        (1, 1, 0.9, 0.9),
    ])
    assert profile.max_x > profile.min_x
    assert profile.max_y > profile.min_y
