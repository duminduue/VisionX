"""Tests for facial-tracking unified input adaptation."""

import pytest

from app.core.facial_tracking_input_adapter import FacialTrackingInputAdapter
from app.core.unified_input import InputAction, InputSource


@pytest.mark.parametrize(
    ("label", "action"),
    [
        ("head_move", InputAction.MOVE_CURSOR),
        ("move", InputAction.MOVE_CURSOR),
        ("move_cursor", InputAction.MOVE_CURSOR),
        ("left_click", InputAction.LEFT_CLICK),
        ("right_click", InputAction.RIGHT_CLICK),
        ("scroll", InputAction.SCROLL),
        ("pause", InputAction.PAUSE),
        ("resume", InputAction.RESUME),
        ("stop", InputAction.STOP),
        ("none", InputAction.NONE),
    ],
)
def test_maps_supported_facial_actions(label, action):
    event = FacialTrackingInputAdapter().adapt(label)

    assert event.source is InputSource.FACIAL_TRACKING
    assert event.action is action


def test_adds_head_coordinates_to_payload():
    event = FacialTrackingInputAdapter().adapt("head_move", head_x=0.3, head_y=-0.1)

    assert event.payload == {"head_x": 0.3, "head_y": -0.1}


def test_preserves_confidence_payload_and_timestamp():
    event = FacialTrackingInputAdapter().adapt(
        "head_move",
        confidence=0.78,
        payload={"yaw": 12.0, "pitch": -3.0},
        timestamp=42.0,
    )

    assert event.confidence == 0.78
    assert event.payload == {"yaw": 12.0, "pitch": -3.0}
    assert event.timestamp == 42.0


def test_rejects_unknown_facial_action():
    with pytest.raises(ValueError, match="Unsupported"):
        FacialTrackingInputAdapter().adapt("smile_command")
