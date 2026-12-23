"""Unit tests for eye region extraction."""

from types import SimpleNamespace

from app.eye_tracking.eye_region_detector import EyeRegionDetector


def make_result(count=478):
    landmarks = [
        SimpleNamespace(x=(i % 100) / 100, y=(i % 80) / 100)
        for i in range(count)
    ]
    return SimpleNamespace(multi_face_landmarks=[SimpleNamespace(landmark=landmarks)])


def test_detects_both_eye_regions():
    regions = EyeRegionDetector().detect(make_result())
    assert regions.left is not None
    assert regions.right is not None
    assert len(regions.left.points) == 6
    assert len(regions.right.points) == 6


def test_eye_boxes_have_valid_dimensions():
    regions = EyeRegionDetector().detect(make_result())
    for eye in (regions.left, regions.right):
        assert eye.x_min <= eye.x_max
        assert eye.y_min <= eye.y_max
        assert eye.width >= 0
        assert eye.height >= 0


def test_missing_face_returns_none():
    result = SimpleNamespace(multi_face_landmarks=None)
    regions = EyeRegionDetector().detect(result)
    assert regions.left is None
    assert regions.right is None


def test_insufficient_landmarks_returns_none():
    regions = EyeRegionDetector().detect(make_result(count=300))
    assert regions.left is None
    assert regions.right is None
