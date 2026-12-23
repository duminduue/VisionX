"""Unit tests for gesture tracking pause/resume state."""

from app.gestures.tracking_pause import TrackingPause


def test_tracking_starts_unpaused():
    tracker = TrackingPause()
    assert not tracker.paused
    assert tracker.should_process


def test_can_start_paused():
    tracker = TrackingPause(paused=True)
    assert tracker.paused
    assert not tracker.should_process


def test_pause_disables_processing():
    tracker = TrackingPause()
    assert tracker.pause()
    assert tracker.paused
    assert not tracker.should_process


def test_repeated_pause_is_noop():
    tracker = TrackingPause(paused=True)
    assert not tracker.pause()


def test_resume_enables_processing():
    tracker = TrackingPause(paused=True)
    assert tracker.resume()
    assert not tracker.paused
    assert tracker.should_process


def test_resume_when_already_running_is_noop():
    tracker = TrackingPause()
    assert not tracker.resume()


def test_toggle_changes_pause_state():
    tracker = TrackingPause()
    assert tracker.toggle()
    assert tracker.paused
    assert not tracker.toggle()
    assert not tracker.paused
