"""Unit tests for gaze direction estimation."""

import pytest

from app.eye_tracking.gaze_estimator import GazeEstimator
from app.eye_tracking.iris_detector import IrisPosition
from app.eye_tracking.eye_region_detector import EyeRegion


def make_eye():
    return EyeRegion(0.2, 0.3, 0.6, 0.7, ((0.2, 0.3), (0.6, 0.7)))


def make_iris(x, y):
    return IrisPosition(x, y, ((x, y),))


def test_center_iris_estimates_center_gaze():
    gaze = GazeEstimator().estimate(make_iris(0.4, 0.5), make_eye())
    assert gaze.horizontal == pytest.approx(0.5)
    assert gaze.vertical == pytest.approx(0.5)


def test_edges_map_to_zero_and_one():
    eye = make_eye()
    left_top = GazeEstimator().estimate(make_iris(eye.x_min, eye.y_min), eye)
    right_bottom = GazeEstimator().estimate(make_iris(eye.x_max, eye.y_max), eye)
    assert (left_top.horizontal, left_top.vertical) == (0.0, 0.0)
    assert (right_bottom.horizontal, right_bottom.vertical) == (1.0, 1.0)


def test_outside_iris_position_is_clamped():
    gaze = GazeEstimator().estimate(make_iris(0.9, -0.1), make_eye())
    assert gaze.horizontal == 1.0
    assert gaze.vertical == 0.0


def test_invalid_margin_rejected():
    with pytest.raises(ValueError):
        GazeEstimator(margin=0.5)


def test_zero_size_eye_region_rejected():
    eye = EyeRegion(0.2, 0.3, 0.2, 0.3, ())
    with pytest.raises(ValueError):
        GazeEstimator().estimate(make_iris(0.2, 0.3), eye)
