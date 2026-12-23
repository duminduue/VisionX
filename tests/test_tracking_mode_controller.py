"""Tests for voice activation and deactivation of tracking modes."""

from app.voice.tracking_mode_controller import TrackingModeController


def test_gesture_on_calls_enable_handler():
    calls = []
    result = TrackingModeController(gesture_enable=lambda: calls.append("on")).handle_intent("gesture_on")

    assert result.success
    assert result.mode == "gesture"
    assert result.enabled is True
    assert calls == ["on"]


def test_gesture_off_calls_disable_handler():
    calls = []
    result = TrackingModeController(gesture_disable=lambda: calls.append("off")).handle_intent("gesture_off")

    assert result.success
    assert result.enabled is False
    assert calls == ["off"]


def test_eye_tracking_on_calls_enable_handler():
    calls = []
    result = TrackingModeController(eye_enable=lambda: calls.append("on")).handle_intent("eye_tracking_on")

    assert result.success
    assert result.mode == "eye_tracking"
    assert calls == ["on"]


def test_eye_tracking_off_calls_disable_handler():
    calls = []
    result = TrackingModeController(eye_disable=lambda: calls.append("off")).handle_intent("eye_tracking_off")

    assert result.success
    assert result.enabled is False
    assert calls == ["off"]


def test_unknown_intent_is_rejected():
    result = TrackingModeController().handle_intent("launch_app")

    assert not result.success
    assert "unsupported" in result.message.lower()


def test_unknown_mode_is_rejected():
    result = TrackingModeController().set_mode("face", True)

    assert not result.success
    assert "mode must" in result.message.lower()


def test_missing_handler_returns_error():
    result = TrackingModeController().handle_intent("gesture_on")

    assert not result.success
    assert "no handler" in result.message.lower()


def test_handler_error_is_reported():
    def fail():
        raise RuntimeError("camera busy")

    result = TrackingModeController(gesture_enable=fail).handle_intent("gesture_on")

    assert not result.success
    assert "camera busy" in result.message
