"""Synthetic accuracy checks for calibrated gaze screen mapping."""

from app.eye_tracking.calibration import CalibrationProfile
from app.eye_tracking.calibrated_mapper import CalibratedGazeMapper


def test_calibrated_corner_targets_map_to_expected_pixels():
    mapper = CalibratedGazeMapper(CalibrationProfile(0.1, 0.9, 0.1, 0.9), 1280, 720)
    assert mapper.map(0.1, 0.1).x == 0
    assert mapper.map(0.1, 0.1).y == 0
    assert mapper.map(0.9, 0.9).x == 1279
    assert mapper.map(0.9, 0.9).y == 719


def test_calibrated_center_target_maps_near_screen_center():
    mapper = CalibratedGazeMapper(CalibrationProfile(0.1, 0.9, 0.1, 0.9), 1920, 1080)
    point = mapper.map(0.5, 0.5)
    assert abs(point.x - 959) <= 1
    assert abs(point.y - 539) <= 1


def test_points_remain_within_screen_bounds():
    mapper = CalibratedGazeMapper(CalibrationProfile(0.2, 0.8, 0.2, 0.8), 1366, 768)
    for gaze_x, gaze_y in ((0, 0), (0.2, 0.2), (0.5, 0.5), (0.8, 0.8), (1, 1)):
        point = mapper.map(gaze_x, gaze_y)
        assert 0 <= point.x <= 1365
        assert 0 <= point.y <= 767


def test_calibrated_mapper_is_monotonic():
    mapper = CalibratedGazeMapper(CalibrationProfile(0.2, 0.8, 0.2, 0.8), 1000, 800)
    points = [mapper.map(x, x) for x in (0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8)]
    assert all(a.x <= b.x and a.y <= b.y for a, b in zip(points, points[1:]))
