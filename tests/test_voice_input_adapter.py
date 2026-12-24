"""Tests for voice unified input adaptation."""

import pytest

from app.core.unified_input import InputAction, InputSource
from app.core.voice_input_adapter import VoiceInputAdapter


@pytest.mark.parametrize(
    ("intent", "action"),
    [
        ("move_cursor", InputAction.MOVE_CURSOR),
        ("left_click", InputAction.LEFT_CLICK),
        ("right_click", InputAction.RIGHT_CLICK),
        ("double_click", InputAction.DOUBLE_CLICK),
        ("scroll", InputAction.SCROLL),
        ("key_command", InputAction.KEY_COMMAND),
        ("mode_control", InputAction.MODE_CONTROL),
        ("pause", InputAction.PAUSE),
        ("resume", InputAction.RESUME),
        ("stop", InputAction.STOP),
        ("none", InputAction.NONE),
    ],
)
def test_maps_supported_voice_intents(intent, action):
    event = VoiceInputAdapter().adapt(intent)

    assert event.source is InputSource.VOICE
    assert event.action is action


def test_normalizes_intent_whitespace_and_case():
    event = VoiceInputAdapter().adapt("  LEFT_CLICK  ")

    assert event.action is InputAction.LEFT_CLICK


def test_preserves_confidence_payload_timestamp_and_command_id():
    event = VoiceInputAdapter().adapt(
        "key_command",
        confidence=0.92,
        payload={"key": "enter", "transcript": "press enter"},
        timestamp=31.5,
        command_id="voice-123",
    )

    assert event.confidence == 0.92
    assert event.payload == {"key": "enter", "transcript": "press enter"}
    assert event.timestamp == 31.5
    assert event.command_id == "voice-123"


def test_copies_payload_dictionary():
    original = {"key": "escape"}
    event = VoiceInputAdapter().adapt("key_command", payload=original)
    original["key"] = "changed"

    assert event.payload == {"key": "escape"}


def test_rejects_unknown_voice_intent():
    with pytest.raises(ValueError, match="Unsupported"):
        VoiceInputAdapter().adapt("launch_magic")
