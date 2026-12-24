"""Tests for unified input conflict resolution."""

from app.core.input_conflict_resolver import InputConflictResolver
from app.core.unified_input import InputAction, InputSource, UnifiedInput


def make_event(source, action, confidence=0.9):
    return UnifiedInput(source=source, action=action, confidence=confidence, payload={})


def test_empty_batch_resolves_to_none():
    assert InputConflictResolver().resolve([]) is None


def test_stop_safety_event_wins_over_cursor_move():
    resolver = InputConflictResolver()
    move = make_event(InputSource.GESTURE, InputAction.MOVE_CURSOR)
    stop = make_event(InputSource.VOICE, InputAction.STOP)

    assert resolver.resolve([move, stop]) is stop


def test_pause_wins_over_regular_action():
    resolver = InputConflictResolver()
    click = make_event(InputSource.VOICE, InputAction.LEFT_CLICK)
    pause = make_event(InputSource.GESTURE, InputAction.PAUSE)

    assert resolver.resolve([click, pause]) is pause


def test_cursor_conflict_uses_priority_policy():
    resolver = InputConflictResolver()
    gesture = make_event(InputSource.GESTURE, InputAction.MOVE_CURSOR)
    voice = make_event(InputSource.VOICE, InputAction.MOVE_CURSOR)

    assert resolver.resolve([gesture, voice]) is voice


def test_non_cursor_conflict_uses_priority_policy():
    resolver = InputConflictResolver()
    gesture_click = make_event(InputSource.GESTURE, InputAction.LEFT_CLICK)
    voice_scroll = make_event(InputSource.VOICE, InputAction.SCROLL)

    assert resolver.resolve([gesture_click, voice_scroll]) is voice_scroll


def test_non_actionable_batch_resolves_to_none():
    resolver = InputConflictResolver()
    no_op = make_event(InputSource.GESTURE, InputAction.NONE)

    assert resolver.resolve([no_op]) is None


def test_single_event_passes_through():
    event = make_event(InputSource.EYE_TRACKING, InputAction.MOVE_CURSOR)

    assert InputConflictResolver().resolve([event]) is event


def test_detects_competing_events():
    resolver = InputConflictResolver()
    events = [
        make_event(InputSource.GESTURE, InputAction.MOVE_CURSOR),
        make_event(InputSource.VOICE, InputAction.LEFT_CLICK),
    ]

    assert resolver.has_conflict(events)


def test_single_event_is_not_a_conflict():
    event = make_event(InputSource.VOICE, InputAction.SCROLL)

    assert not InputConflictResolver().has_conflict([event])
