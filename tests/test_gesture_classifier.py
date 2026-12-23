"""Unit tests for basic landmark-based gesture classification."""

import pytest

from app.gestures.gesture_classifier import GestureClassifier


def make_hand(extended_fingers=(), thumb_extended=False):
    points = [[0.5, 0.8] for _ in range(21)]
    # Finger tips and joints: index, middle, ring, pinky.
    pairs = ((8, 6), (12, 10), (16, 14), (20, 18))
    for i, (tip, joint) in enumerate(pairs):
        points[joint] = [0.5 + i * 0.03, 0.5]
        points[tip] = [0.5 + i * 0.03, 0.3 if i in extended_fingers else 0.7]
    points[3] = [0.45, 0.6]
    points[4] = [0.2 if thumb_extended else 0.46, 0.5]
    return points


def test_classifies_fist():
    assert GestureClassifier().classify(make_hand()) == "fist"


def test_classifies_open_palm():
    assert GestureClassifier().classify(make_hand((0, 1, 2, 3), True)) == "open_palm"


def test_classifies_pointing_gesture():
    assert GestureClassifier().classify(make_hand((0,))) == "point"


def test_classifies_two_fingers():
    assert GestureClassifier().classify(make_hand((0, 1))) == "two_fingers"


def test_classifies_thumbs_up():
    assert GestureClassifier().classify(make_hand((), True)) == "thumbs_up"


def test_unknown_pose_returns_unknown():
    assert GestureClassifier().classify(make_hand((0, 2), True)) == "unknown"


@pytest.mark.parametrize("landmarks", [[], [[0, 0]] * 20, [[0, 0]] * 22])
def test_invalid_landmark_count_is_rejected(landmarks):
    with pytest.raises(ValueError):
        GestureClassifier().classify(landmarks)


def test_landmark_values_are_converted_to_float():
    landmarks = [[int(x), int(y)] for x, y in make_hand()]
    assert GestureClassifier().classify(landmarks) == "fist"
