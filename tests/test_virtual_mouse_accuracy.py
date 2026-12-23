"""Accuracy tests for hand-to-screen virtual mouse coordinate conversion."""

import pytest

from app.control.hand_screen_converter import HandScreenConverter


def test_camera_center_maps_to_screen_center():
    converter = HandScreenConverter(screen_width=1920, screen_height=1080)
    px, py = converter.convert(0.5, 0.5)
    assert px == pytest.approx(960, abs=2)
    assert py == pytest.approx(540, abs=2)


def test_top_left_active_region_maps_near_screen_origin():
    converter = HandScreenConverter(screen_width=1920, screen_height=1080)
    px, py = converter.convert(0.1, 0.1)
    assert px == 0
    assert py == 0


def test_bottom_right_active_region_maps_near_screen_edge():
    converter = HandScreenConverter(screen_width=1920, screen_height=1080)
    px, py = converter.convert(0.9, 0.9)
    assert px == 1919
    assert py == 1079


def test_center_mapping_is_consistent_for_multiple_screen_sizes():
    for width, height in ((1280, 720), (1366, 768), (1920, 1080)):
        converter = HandScreenConverter(screen_width=width, screen_height=height)
        px, py = converter.convert(0.5, 0.5)
        assert px == pytest.approx(width / 2, abs=2)
        assert py == pytest.approx(height / 2, abs=2)
