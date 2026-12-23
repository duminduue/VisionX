"""Unit tests for eye tracking pause and resume."""

from app.eye_tracking.eye_tracking_pause import EyeTrackingPause


def test_starts_unpaused_by_default():
    pause = EyeTrackingPause()
    assert not pause.paused
    assert pause.should_process


def test_pause_stops_processing():
    pause = EyeTrackingPause()
    pause.pause()
    assert pause.paused
    assert not pause.should_process


def test_resume_restores_processing():
    pause = EyeTrackingPause(paused=True)
    pause.resume()
    assert not pause.paused
    assert pause.should_process


def test_toggle_pause_and_resume():
    pause = EyeTrackingPause()
    assert not pause.toggle()
    assert pause.paused
    assert pause.toggle()
    assert not pause.paused


def test_repeated_pause_is_safe():
    pause = EyeTrackingPause()
    pause.pause()
    pause.pause()
    assert pause.paused


def test_repeated_resume_is_safe():
    pause = EyeTrackingPause(paused=True)
    pause.resume()
    pause.resume()
    assert not pause.paused
