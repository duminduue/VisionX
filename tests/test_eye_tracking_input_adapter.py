"""Tests for eye-tracking unified input adaptation."""

import pytest

from app.core.eye_tracking_input_adapter import EyeTrackingInputAdapter
from app.core.unified_input import InputAction, InputSource


@pytest.mark.parametrize(
    ("label", "action"),
    [
        ("gaze_move", InputAction.MOVE_CURSOR),
        ("move", InputAction.MOVE_CURSOR),
        ("move_cursor", InputAction.MOVE_CURSOR),
        ("dwell_click", InputAction.LEFT_CLICK),
        ("left_click", InputAction.LEFT_CLICK),
        ("right_click", InputAction.RIGHT_CLICK),
        ("scroll", InputAction.SCROLL),
        ("pause", InputAction.PAUSE),
        ("resume", InputAction.RESUME),
        ("stop", InputAction.STOP),
        ("none", InputAction.NONE),
    ],
)
def test_adapts_supported_gaze_actions(label, action):
    event = EyeTrackingInputAdapter().adapt(label)

    assert event.source is InputSource.EYE_TRACKING
    assert event.action is action


def test_screen_coordinates_are_added_to_payload():
    event = EyeTrackingInputAdapter().adapt("gaze_move", screen_x=500, screen_y=240)

    assert event.payload == {"x": 500, "y": 240}


def test_preserves_confidence_payload_and_timestamp():
    event = EyeTrackingInputAdapter().adapt(
        "dwell_click",
        confidence=0.85,
        payload={"dwell_ms": 900},
        timestamp=25.0,
    )

    assert event.confidence == 0.85
    assert event.payload == {"dwell_ms": 900}
    assert event.timestamp == 25.0


def test_unknown_gaze_action_is_rejected():
    with pytest.raises(ValueError, match="Unsupported"):
        EyeTrackingInputAdapter().adapt("blink_twice")
