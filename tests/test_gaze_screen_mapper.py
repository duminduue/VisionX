"""Unit tests for gaze screen coordinate mapping."""

import pytest

from app.eye_tracking.screen_mapper import GazeScreenMapper


def test_center_maps_to_screen_center():
    mapper = GazeScreenMapper(1920, 1080)
    point = mapper.map(0.5, 0.5)
    assert point.x == round((1920 - 1) / 2)
    assert point.y == round((1080 - 1) / 2)


def test_corners_map_to_screen_bounds():
    mapper = GazeScreenMapper(1280, 720)
    assert mapper.map(0, 0).x == 0
    assert mapper.map(0, 0).y == 0
    assert mapper.map(1, 1).x == 1279
    assert mapper.map(1, 1).y == 719


def test_margin_restricts_cursor_area():
    mapper = GazeScreenMapper(1000, 800, margin=0.1)
    point = mapper.map(0, 0)
    assert point.x == round(999 * 0.1)
    assert point.y == round(799 * 0.1)


def test_invalid_screen_dimensions_rejected():
    with pytest.raises(ValueError):
        GazeScreenMapper(0, 720)


def test_out_of_range_gaze_rejected():
    mapper = GazeScreenMapper(1280, 720)
    with pytest.raises(ValueError):
        mapper.map(1.1, 0.5)
    with pytest.raises(ValueError):
        mapper.map(0.5, -0.1)
