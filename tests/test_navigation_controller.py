"""Tests for voice navigation commands."""

from app.voice.navigation_controller import NavigationController


def test_back_sends_alt_left_hotkey():
    calls = []
    result = NavigationController(hotkey=lambda *keys: calls.append(keys)).back()

    assert result.success
    assert result.action == "back"
    assert calls == [("alt", "left")]


def test_forward_sends_alt_right_hotkey():
    calls = []
    result = NavigationController(hotkey=lambda *keys: calls.append(keys)).forward()

    assert result.success
    assert result.action == "forward"
    assert calls == [("alt", "right")]


def test_invalid_action_is_rejected():
    calls = []
    result = NavigationController(hotkey=lambda *keys: calls.append(keys)).navigate("refresh")

    assert not result.success
    assert calls == []


def test_backend_error_is_reported():
    def fail(*keys):
        raise OSError("keyboard unavailable")

    result = NavigationController(hotkey=fail).back()

    assert not result.success
    assert "navigation failed" in result.message.lower()


def test_action_matching_ignores_case_and_whitespace():
    calls = []
    result = NavigationController(hotkey=lambda *keys: calls.append(keys)).navigate(" FORWARD ")

    assert result.success
    assert calls == [("alt", "right")]


def test_missing_backend_dependency_is_reported():
    def unavailable(*keys):
        raise RuntimeError("pyautogui missing")

    result = NavigationController(hotkey=unavailable).forward()

    assert not result.success
    assert "pyautogui missing" in result.message
