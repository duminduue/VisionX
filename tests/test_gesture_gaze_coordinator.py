"""Tests for gesture and gaze coordination."""

import pytest

from app.core.gesture_gaze_coordinator import GestureGazeCoordinator
from app.core.unified_input import InputAction, InputSource, UnifiedInput


def make_event(source, x=100, y=200, action=InputAction.MOVE_CURSOR, confidence=0.9):
    return UnifiedInput(
        source=source,
        action=action,
        confidence=confidence,
        payload={"x": x, "y": y},
    )


def test_gaze_only_event_passes_through():
    gaze = make_event(InputSource.EYE_TRACKING)

    assert GestureGazeCoordinator().coordinate(None, gaze) is gaze


def test_gesture_only_event_passes_through():
    gesture = make_event(InputSource.GESTURE)

    assert GestureGazeCoordinator().coordinate(gesture, None) is gesture


def test_returns_none_when_no_cursor_events():
    assert GestureGazeCoordinator().coordinate(None, None) is None


def test_blends_coordinates_using_gaze_weight():
    gesture = make_event(InputSource.GESTURE, 0, 100)
    gaze = make_event(InputSource.EYE_TRACKING, 100, 200)

    result = GestureGazeCoordinator(0.25).coordinate(gesture, gaze)

    assert result.payload["x"] == 25
    assert result.payload["y"] == 125
    assert result.source is InputSource.GESTURE


def test_blended_confidence_uses_lower_input_confidence():
    gesture = make_event(InputSource.GESTURE, confidence=0.8)
    gaze = make_event(InputSource.EYE_TRACKING, confidence=0.6)

    result = GestureGazeCoordinator().coordinate(gesture, gaze)

    assert result.confidence == 0.6


def test_prefers_gaze_when_coordinates_cannot_be_blended():
    gesture = UnifiedInput(
        source=InputSource.GESTURE,
        action=InputAction.MOVE_CURSOR,
        confidence=0.8,
        payload={},
    )
    gaze = UnifiedInput(
        source=InputSource.EYE_TRACKING,
        action=InputAction.MOVE_CURSOR,
        confidence=0.9,
        payload={},
    )

    assert GestureGazeCoordinator().coordinate(gesture, gaze) is gaze


def test_non_cursor_action_is_ignored():
    click = make_event(InputSource.GESTURE, action=InputAction.LEFT_CLICK)
    gaze = make_event(InputSource.EYE_TRACKING)

    assert GestureGazeCoordinator().coordinate(click, gaze) is gaze


@pytest.mark.parametrize("weight", [-0.1, 1.1])
def test_invalid_gaze_weight_is_rejected(weight):
    with pytest.raises(ValueError):
        GestureGazeCoordinator(weight)
