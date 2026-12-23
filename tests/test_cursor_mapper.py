"""Unit tests for VisionX cursor coordinate mapping."""

import pytest

from app.control.cursor_mapper import CursorMapper


def test_maps_top_left_and_bottom_right():
    mapper = CursorMapper(1920, 1080, margin=0)
    assert mapper.map_coordinates(0, 0) == (0, 0)
    assert mapper.map_coordinates(1, 1) == (1919, 1079)


def test_maps_center():
    mapper = CursorMapper(1000, 800, margin=0)
    assert mapper.map_coordinates(0.5, 0.5) == (500, 400)


def test_margin_clamps_edge_positions_to_screen():
    mapper = CursorMapper(1920, 1080, margin=0.1)
    assert mapper.map_coordinates(0, 0) == (0, 0)
    assert mapper.map_coordinates(1, 1) == (1919, 1079)


@pytest.mark.parametrize("width,height", [(0, 1080), (1920, 0), (-1, 10)])
def test_rejects_invalid_screen_dimensions(width, height):
    with pytest.raises(ValueError):
        CursorMapper(width, height)


@pytest.mark.parametrize("x,y", [(-0.1, 0.5), (1.1, 0.5), (0.5, -0.1), (0.5, 1.1)])
def test_rejects_coordinates_outside_normalized_range(x, y):
    mapper = CursorMapper(1920, 1080)
    with pytest.raises(ValueError):
        mapper.map_coordinates(x, y)


def test_rejects_invalid_margin():
    with pytest.raises(ValueError):
        CursorMapper(1920, 1080, margin=0.5)
