"""Unit tests for normalized iris landmark extraction."""

from types import SimpleNamespace

from app.eye_tracking.iris_detector import IrisDetector


def make_result(count=478):
    landmarks = [
        SimpleNamespace(x=i / 1000, y=i / 2000, z=-i / 3000)
        for i in range(count)
    ]
    face = SimpleNamespace(landmark=landmarks)
    return SimpleNamespace(multi_face_landmarks=[face])


def test_detect_extracts_left_and_right_iris_centers():
    detection = IrisDetector().detect(make_result())
    assert detection.left is not None
    assert detection.right is not None
    assert len(detection.left.points) == 4
    assert len(detection.right.points) == 4
    assert 0.0 <= detection.left.center_x <= 1.0
    assert 0.0 <= detection.left.center_y <= 1.0


def test_no_face_returns_none_positions():
    result = SimpleNamespace(multi_face_landmarks=None)
    detection = IrisDetector().detect(result)
    assert detection.left is None
    assert detection.right is None


def test_missing_refined_iris_landmarks_returns_none():
    detection = IrisDetector().detect(make_result(count=468))
    assert detection.left is None
    assert detection.right is None


def test_uses_first_detected_face():
    result = make_result()
    second = make_result()
    result.multi_face_landmarks.append(second.multi_face_landmarks[0])
    detection = IrisDetector().detect(result)
    assert detection.left is not None
    assert detection.left.center_x == sum(i / 1000 for i in (474, 475, 476, 477)) / 4
