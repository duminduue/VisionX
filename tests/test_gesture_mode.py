"""Unit tests for gesture mode state."""

from app.gestures.gesture_mode import GestureMode


def test_gesture_mode_defaults_inactive():
    assert not GestureMode().active


def test_can_start_active():
    assert GestureMode(active=True).active


def test_activate_changes_state():
    mode = GestureMode()
    assert mode.activate()
    assert mode.active


def test_activate_when_already_active_returns_false():
    mode = GestureMode(active=True)
    assert not mode.activate()
    assert mode.active


def test_deactivate_changes_state():
    mode = GestureMode(active=True)
    assert mode.deactivate()
    assert not mode.active


def test_deactivate_when_inactive_returns_false():
    mode = GestureMode()
    assert not mode.deactivate()
    assert not mode.active


def test_toggle_returns_new_state():
    mode = GestureMode()
    assert mode.toggle()
    assert mode.active
    assert not mode.toggle()
    assert not mode.active
