"""Tests for gesture-to-unified-input adaptation."""

import pytest

from app.core.gesture_input_adapter import GestureInputAdapter
from app.core.unified_input import InputAction, InputSource


@pytest.mark.parametrize(
    ("label", "action"),
    [
        ("move", InputAction.MOVE_CURSOR),
        ("left_click", InputAction.LEFT_CLICK),
        ("right_click", InputAction.RIGHT_CLICK),
        ("double_click", InputAction.DOUBLE_CLICK),
        ("scroll", InputAction.SCROLL),
        ("pause", InputAction.PAUSE),
        ("resume", InputAction.RESUME),
        ("stop", InputAction.STOP),
        ("none", InputAction.NONE),
    ],
)
def test_adapts_supported_gesture_labels(label, action):
    event = GestureInputAdapter().adapt(label)

    assert event.source is InputSource.GESTURE
    assert event.action is action


def test_normalizes_case_and_whitespace():
    event = GestureInputAdapter().adapt(" LEFT_CLICK ")

    assert event.action is InputAction.LEFT_CLICK


def test_preserves_confidence_payload_and_timestamp():
    event = GestureInputAdapter().adapt(
        "move", confidence=0.8, payload={"x": 20, "y": 30}, timestamp=42.0
    )

    assert event.confidence == 0.8
    assert event.payload == {"x": 20, "y": 30}
    assert event.timestamp == 42.0


def test_unknown_gesture_is_rejected():
    with pytest.raises(ValueError, match="Unsupported"):
        GestureInputAdapter().adapt("wave_unknown")
