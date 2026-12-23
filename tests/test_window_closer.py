"""Tests for voice-controlled window closing."""

from app.voice.window_closer import WindowCloser


def test_close_requests_close_for_matching_window():
    closed = []
    closer = WindowCloser(
        title_provider=lambda: ["Visual Studio Code", "Calculator"],
        closer=lambda title: closed.append(title) or True,
    )

    result = closer.close(" code ")

    assert result.success
    assert result.window_title == "Visual Studio Code"
    assert closed == ["Visual Studio Code"]


def test_missing_target_returns_friendly_error():
    result = WindowCloser(title_provider=lambda: [], closer=lambda title: True).close(" ")

    assert not result.success
    assert "specify a window" in result.message.lower()


def test_no_matching_window_is_not_closed():
    closed = []
    closer = WindowCloser(
        title_provider=lambda: ["Calculator"],
        closer=lambda title: closed.append(title) or True,
    )

    result = closer.close("browser")

    assert not result.success
    assert closed == []
    assert "no open window" in result.message.lower()


def test_close_failure_is_reported():
    closer = WindowCloser(
        title_provider=lambda: ["Notepad"],
        closer=lambda title: False,
    )

    result = closer.close("notepad")

    assert not result.success
    assert "could not close" in result.message.lower()


def test_title_matching_ignores_case_and_extra_spaces():
    closer = WindowCloser(
        title_provider=lambda: ["  My   Browser Window  "],
        closer=lambda title: True,
    )

    result = closer.close("MY BROWSER")

    assert result.success


def test_provider_dependency_error_is_returned():
    def unavailable():
        raise RuntimeError("pygetwindow missing")

    result = WindowCloser(title_provider=unavailable).close("notepad")

    assert not result.success
    assert "pygetwindow missing" in result.message
