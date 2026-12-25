"""Tests for voice override behavior."""

import pytest

from app.core.unified_input import InputAction, InputSource, UnifiedInput
from app.core.voice_override_controller import VoiceOverrideController


def make_event(source, action=InputAction.MOVE_CURSOR, confidence=0.9):
    return UnifiedInput(source=source, action=action, confidence=confidence, payload={})


def test_high_confidence_voice_event_overrides_current_event():
    controller = VoiceOverrideController()
    voice = make_event(InputSource.VOICE, InputAction.LEFT_CLICK)
    gesture = make_event(InputSource.GESTURE, InputAction.MOVE_CURSOR)

    assert controller.select(voice, gesture) is voice


def test_low_confidence_voice_does_not_override():
    controller = VoiceOverrideController(0.8)
    voice = make_event(InputSource.VOICE, confidence=0.7)
    gesture = make_event(InputSource.GESTURE)

    assert controller.select(voice, gesture) is gesture


def test_non_voice_event_cannot_override():
    controller = VoiceOverrideController()
    gaze = make_event(InputSource.EYE_TRACKING)
    gesture = make_event(InputSource.GESTURE)

    assert controller.select(gaze, gesture) is gesture


def test_voice_event_is_override_at_threshold():
    controller = VoiceOverrideController(0.7)

    assert controller.is_override(make_event(InputSource.VOICE, confidence=0.7))


def test_none_action_is_not_override():
    controller = VoiceOverrideController()

    assert not controller.is_override(make_event(InputSource.VOICE, InputAction.NONE))


@pytest.mark.parametrize(
    "action",
    [InputAction.PAUSE, InputAction.RESUME, InputAction.STOP, InputAction.MODE_CONTROL],
)
def test_safety_and_mode_voice_commands_can_interrupt(action):
    assert VoiceOverrideController().can_interrupt(make_event(InputSource.VOICE, action))


def test_regular_voice_command_cannot_interrupt():
    assert not VoiceOverrideController().can_interrupt(
        make_event(InputSource.VOICE, InputAction.LEFT_CLICK)
    )


@pytest.mark.parametrize("threshold", [-0.1, 1.1, "bad"])
def test_invalid_threshold_is_rejected(threshold):
    with pytest.raises(ValueError):
        VoiceOverrideController(threshold)
