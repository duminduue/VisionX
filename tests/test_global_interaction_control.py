"""Tests for global VisionX interaction controls."""

from app.core.global_interaction_control import GlobalInteractionControl
from app.core.interaction_mode_manager import InteractionMode, InteractionModeManager
from app.core.unified_input import InputAction, InputSource, UnifiedInput


def make_event(action):
    return UnifiedInput(
        source=InputSource.VOICE,
        action=action,
        confidence=1.0,
        payload={},
    )


def test_pause_blocks_regular_events_but_allows_control_events():
    manager = InteractionModeManager(InteractionMode.MULTIMODAL)
    control = GlobalInteractionControl(manager)
    control.pause()

    assert not control.allows(make_event(InputAction.MOVE_CURSOR))
    assert control.allows(make_event(InputAction.PAUSE))
    assert control.allows(make_event(InputAction.RESUME))
    assert control.allows(make_event(InputAction.STOP))


def test_resume_restores_mode_and_allows_regular_events():
    manager = InteractionModeManager(InteractionMode.VOICE)
    control = GlobalInteractionControl(manager)
    control.pause()

    assert control.resume()
    assert manager.current_mode is InteractionMode.VOICE
    assert control.allows(make_event(InputAction.MOVE_CURSOR))


def test_emergency_stop_blocks_all_events():
    control = GlobalInteractionControl(InteractionModeManager())
    control.emergency_stop()

    assert control.is_emergency_stopped
    for action in InputAction:
        assert not control.allows(make_event(action))


def test_resume_cannot_clear_emergency_stop():
    manager = InteractionModeManager()
    control = GlobalInteractionControl(manager)
    control.emergency_stop()

    assert not control.resume()
    assert control.is_emergency_stopped


def test_reset_emergency_stop_clears_latch_but_keeps_paused():
    manager = InteractionModeManager()
    control = GlobalInteractionControl(manager)
    control.emergency_stop()

    assert control.reset_emergency_stop()
    assert not control.is_emergency_stopped
    assert manager.is_paused
    assert not control.allows(make_event(InputAction.MOVE_CURSOR))


def test_reset_without_emergency_stop_returns_false():
    control = GlobalInteractionControl(InteractionModeManager())

    assert not control.reset_emergency_stop()


def test_stop_event_is_allowed_when_not_emergency_stopped():
    control = GlobalInteractionControl(InteractionModeManager())

    assert control.allows(make_event(InputAction.STOP))
