"""Accuracy tests for the virtual mouse coordinate pipeline."""

import pytest

from app.control.cursor_mapper import CursorMapper
from app.control.hand_screen_converter import HandScreenConverter


def test_camera_center_maps_to_screen_center():
    mapper = CursorMapper(screen_width=1920, screen_height=1080)
    converter = HandScreenConverter()
    x, y = converter.convert(0.5, 0.5)
    px, py = mapper.map_coordinates(x, y)
    assert px == pytest.approx(960, abs=2)
    assert py == pytest.approx(540, abs=2)


def test_top_left_active_region_maps_near_screen_origin():
    mapper = CursorMapper(screen_width=1920, screen_height=1080)
    converter = HandScreenConverter()
    x, y = converter.convert(0.1, 0.1)
    px, py = mapper.map_coordinates(x, y)
    assert px == pytest.approx(0, abs=2)
    assert py == pytest.approx(0, abs=2)


def test_bottom_right_active_region_maps_near_screen_edge():
    mapper = CursorMapper(screen_width=1920, screen_height=1080)
    converter = HandScreenConverter()
    x, y = converter.convert(0.9, 0.9)
    px, py = mapper.map_coordinates(x, y)
    assert px == pytest.approx(1919, abs=2)
    assert py == pytest.approx(1079, abs=2)


def test_center_mapping_is_consistent_for_multiple_screen_sizes():
    for width, height in ((1280, 720), (1366, 768), (1920, 1080)):
        mapper = CursorMapper(screen_width=width, screen_height=height)
        converter = HandScreenConverter()
        x, y = converter.convert(0.5, 0.5)
        px, py = mapper.map_coordinates(x, y)
        assert px == pytest.approx(width / 2, abs=2)
        assert py == pytest.approx(height / 2, abs=2)
