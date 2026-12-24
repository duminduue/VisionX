"""Tests for normalized multimodal input events."""

import pytest

from app.core.unified_input import InputAction, InputSource, UnifiedInput


@pytest.mark.parametrize("source", list(InputSource))
def test_event_accepts_each_input_source(source):
    event = UnifiedInput(source=source, action=InputAction.MOVE_CURSOR)

    assert event.source is source
    assert event.is_actionable


def test_event_defaults_timestamp_and_confidence():
    event = UnifiedInput(source=InputSource.GESTURE, action=InputAction.LEFT_CLICK)

    assert event.timestamp > 0
    assert event.confidence == 1.0


def test_confidence_below_range_is_rejected():
    with pytest.raises(ValueError):
        UnifiedInput(source=InputSource.VOICE, action=InputAction.KEY_COMMAND, confidence=-0.1)


def test_confidence_above_range_is_rejected():
    with pytest.raises(ValueError):
        UnifiedInput(source=InputSource.VOICE, action=InputAction.KEY_COMMAND, confidence=1.1)


def test_negative_timestamp_is_rejected():
    with pytest.raises(ValueError):
        UnifiedInput(source=InputSource.GESTURE, action=InputAction.MOVE_CURSOR, timestamp=-1)


def test_non_dictionary_payload_is_rejected():
    with pytest.raises(TypeError):
        UnifiedInput(source=InputSource.VOICE, action=InputAction.KEY_COMMAND, payload="bad")


def test_none_action_is_not_actionable():
    event = UnifiedInput(source=InputSource.FACIAL_TRACKING, action=InputAction.NONE)

    assert not event.is_actionable


def test_with_confidence_returns_copy_and_preserves_data():
    event = UnifiedInput(
        source=InputSource.EYE_TRACKING,
        action=InputAction.MOVE_CURSOR,
        timestamp=12.5,
        confidence=0.7,
        payload={"x": 320, "y": 240},
        command_id="gaze-1",
    )
    updated = event.with_confidence(0.9)

    assert updated is not event
    assert updated.confidence == 0.9
    assert updated.payload == event.payload
    assert updated.command_id == event.command_id
    assert event.confidence == 0.7
