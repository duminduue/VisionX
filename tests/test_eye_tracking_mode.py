"""Unit tests for eye tracking mode state."""

from app.eye_tracking.eye_tracking_mode import EyeTrackingMode


def test_mode_starts_inactive():
    mode = EyeTrackingMode()
    assert not mode.active
    assert not mode.should_process


def test_activate_enables_processing():
    mode = EyeTrackingMode()
    mode.activate()
    assert mode.active
    assert mode.should_process


def test_pause_and_resume_processing():
    mode = EyeTrackingMode(active=True)
    mode.pause()
    assert mode.paused
    assert not mode.should_process
    mode.resume()
    assert not mode.paused
    assert mode.should_process


def test_deactivate_clears_active_and_paused_state():
    mode = EyeTrackingMode(active=True)
    mode.pause()
    mode.deactivate()
    assert not mode.active
    assert not mode.paused
    assert not mode.should_process


def test_toggle_changes_active_state():
    mode = EyeTrackingMode()
    assert mode.toggle()
    assert mode.active
    assert not mode.toggle()
    assert not mode.active


def test_pause_inactive_mode_does_not_activate():
    mode = EyeTrackingMode()
    mode.pause()
    assert not mode.active
    assert not mode.should_process


def test_resume_inactive_mode_does_not_activate():
    mode = EyeTrackingMode()
    mode.resume()
    assert not mode.active
    assert not mode.should_process
