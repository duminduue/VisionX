"""Tests for unified input priority policy."""

from app.core.input_priority import InputPriority
from app.core.unified_input import InputAction, InputSource, UnifiedInput


def event(source, action=InputAction.MOVE_CURSOR):
    return UnifiedInput(source=source, action=action, confidence=0.9, payload={})


def test_voice_has_highest_regular_source_priority():
    assert InputPriority.score(event(InputSource.VOICE)) > InputPriority.score(
        event(InputSource.FACIAL_TRACKING)
    )


def test_facial_priority_exceeds_eye_and_gesture():
    assert InputPriority.score(event(InputSource.FACIAL_TRACKING)) > InputPriority.score(
        event(InputSource.EYE_TRACKING)
    )
    assert InputPriority.score(event(InputSource.EYE_TRACKING)) > InputPriority.score(
        event(InputSource.GESTURE)
    )


def test_safety_action_has_priority_over_regular_event():
    assert InputPriority.score(event(InputSource.GESTURE, InputAction.STOP)) > InputPriority.score(
        event(InputSource.VOICE)
    )


def test_pause_resume_and_stop_are_safety_actions():
    regular = event(InputSource.VOICE)
    for action in (InputAction.PAUSE, InputAction.RESUME, InputAction.STOP):
        assert InputPriority.score(event(InputSource.GESTURE, action)) > InputPriority.score(regular)


def test_choose_returns_highest_priority_event():
    gesture = event(InputSource.GESTURE)
    voice = event(InputSource.VOICE)
    chosen = InputPriority.choose([gesture, voice])

    assert chosen is voice


def test_choose_empty_list_returns_none():
    assert InputPriority.choose([]) is None


def test_equal_priority_keeps_first_event():
    first = event(InputSource.VOICE, InputAction.MOVE_CURSOR)
    second = event(InputSource.VOICE, InputAction.SCROLL)

    assert InputPriority.choose([first, second]) is first
