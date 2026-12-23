"""Tests for voice-controlled window switching."""

from app.voice.window_switcher import WindowSwitcher


def test_switch_activates_matching_window():
    activated = []
    switcher = WindowSwitcher(
        title_provider=lambda: ["Visual Studio Code", "Calculator"],
        activator=lambda title: activated.append(title) or True,
    )

    result = switcher.switch(" code ")

    assert result.success
    assert result.window_title == "Visual Studio Code"
    assert activated == ["Visual Studio Code"]


def test_missing_target_returns_friendly_error():
    result = WindowSwitcher(title_provider=lambda: [], activator=lambda title: True).switch(" ")

    assert not result.success
    assert "specify a window" in result.message.lower()


def test_no_matching_window_is_not_activated():
    activated = []
    switcher = WindowSwitcher(
        title_provider=lambda: ["Calculator"],
        activator=lambda title: activated.append(title) or True,
    )

    result = switcher.switch("browser")

    assert not result.success
    assert activated == []
    assert "no open window" in result.message.lower()


def test_activation_failure_is_reported():
    switcher = WindowSwitcher(
        title_provider=lambda: ["Notepad"],
        activator=lambda title: False,
    )

    result = switcher.switch("notepad")

    assert not result.success
    assert "could not activate" in result.message.lower()


def test_title_matching_ignores_case_and_extra_spaces():
    switcher = WindowSwitcher(
        title_provider=lambda: ["  My   Browser Window  "],
        activator=lambda title: True,
    )

    result = switcher.switch("MY BROWSER")

    assert result.success


def test_provider_dependency_error_is_returned():
    def unavailable():
        raise RuntimeError("pygetwindow missing")

    result = WindowSwitcher(title_provider=unavailable).switch("notepad")

    assert not result.success
    assert "pygetwindow missing" in result.message
