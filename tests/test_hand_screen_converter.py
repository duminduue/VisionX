"""Tests for camera-normalized hand to desktop coordinate conversion."""

import pytest

from app.control.hand_screen_converter import HandScreenConverter, MappingRegion


def test_default_region_maps_its_corners_to_screen_corners():
    converter = HandScreenConverter(1920, 1080)
    assert converter.convert(0.10, 0.10) == (0, 0)
    assert converter.convert(0.90, 0.90) == (1919, 1079)


def test_default_region_maps_center():
    converter = HandScreenConverter(1920, 1080)
    assert converter.convert(0.50, 0.50) == (960, 540)


def test_points_outside_active_region_are_clamped():
    converter = HandScreenConverter(1920, 1080)
    assert converter.convert(0.0, 0.0) == (0, 0)
    assert converter.convert(1.0, 1.0) == (1919, 1079)


def test_custom_region_conversion():
    region = MappingRegion(left=0.2, top=0.25, right=0.8, bottom=0.75)
    converter = HandScreenConverter(1000, 800, region)
    assert converter.convert(0.2, 0.25) == (0, 0)
    assert converter.convert(0.8, 0.75) == (999, 799)


@pytest.mark.parametrize(
    "region",
    [
        MappingRegion(left=-0.1),
        MappingRegion(left=0.8, right=0.2),
        MappingRegion(top=1.0, bottom=0.5),
        MappingRegion(bottom=1.1),
    ],
)
def test_rejects_invalid_mapping_regions(region):
    with pytest.raises(ValueError):
        HandScreenConverter(1920, 1080, region)


@pytest.mark.parametrize("x,y", [(-0.1, 0.5), (1.1, 0.5), (0.5, -0.1), (0.5, 1.1)])
def test_rejects_non_normalized_landmark_coordinates(x, y):
    converter = HandScreenConverter(1920, 1080)
    with pytest.raises(ValueError):
        converter.convert(x, y)
