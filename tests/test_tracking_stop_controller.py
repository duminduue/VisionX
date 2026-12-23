"""Tests for stopping active tracking modes by voice."""

from app.voice.tracking_stop_controller import TrackingStopController


def test_stops_active_gesture_mode():
    calls = []
    controller = TrackingStopController(
        gesture_is_active=lambda: True,
        gesture_stop=lambda: calls.append("gesture"),
    )

    result = controller.handle_intent("stop_tracking")

    assert result.success
    assert result.stopped_modes == ("gesture",)
    assert calls == ["gesture"]


def test_stops_active_eye_tracking():
    calls = []
    controller = TrackingStopController(
        eye_is_active=lambda: True,
        eye_stop=lambda: calls.append("eye"),
    )

    result = controller.stop_tracking()

    assert result.success
    assert result.stopped_modes == ("eye_tracking",)
    assert calls == ["eye"]


def test_stops_both_active_modes():
    calls = []
    controller = TrackingStopController(
        gesture_is_active=lambda: True,
        gesture_stop=lambda: calls.append("gesture"),
        eye_is_active=lambda: True,
        eye_stop=lambda: calls.append("eye"),
    )

    result = controller.stop_tracking()

    assert result.success
    assert result.stopped_modes == ("gesture", "eye_tracking")
    assert calls == ["gesture", "eye"]


def test_inactive_modes_are_not_stopped():
    calls = []
    controller = TrackingStopController(
        gesture_is_active=lambda: False,
        gesture_stop=lambda: calls.append("gesture"),
        eye_is_active=lambda: False,
        eye_stop=lambda: calls.append("eye"),
    )

    result = controller.stop_tracking()

    assert result.success
    assert result.stopped_modes == ()
    assert calls == []


def test_no_handlers_returns_safe_message():
    result = TrackingStopController().stop_tracking()

    assert result.success
    assert "no configured" in result.message.lower()


def test_unknown_intent_is_rejected():
    result = TrackingStopController().handle_intent("gesture_on")

    assert not result.success
    assert "unsupported" in result.message.lower()


def test_stop_handler_error_is_reported():
    def fail():
        raise RuntimeError("device unavailable")

    controller = TrackingStopController(
        gesture_is_active=lambda: True,
        gesture_stop=fail,
    )

    result = controller.stop_tracking()

    assert not result.success
    assert "device unavailable" in result.message.lower()


def test_activity_check_error_is_reported():
    def fail():
        raise OSError("status unavailable")

    controller = TrackingStopController(gesture_is_active=fail)

    result = controller.stop_tracking()

    assert not result.success
    assert "status unavailable" in result.message.lower()
