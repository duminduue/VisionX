"""Tests for the safe voice application launcher."""

import subprocess

from app.voice.application_launcher import ApplicationLauncher


def test_launch_known_application_uses_runner_without_shell():
    calls = []
    launcher = ApplicationLauncher(
        applications={"calculator": ("calc.exe",)},
        runner=lambda command, **kwargs: calls.append((command, kwargs)),
    )

    result = launcher.launch(" Calculator ")

    assert result.success
    assert result.application == "calculator"
    assert calls == [(["calc.exe"], {"shell": False})]


def test_unknown_application_is_rejected_without_running():
    calls = []
    launcher = ApplicationLauncher(runner=lambda *args, **kwargs: calls.append(args))

    result = launcher.launch("some unknown app")

    assert not result.success
    assert "allowlist" in result.message
    assert calls == []


def test_missing_target_returns_friendly_error():
    launcher = ApplicationLauncher(runner=lambda *args, **kwargs: None)

    result = launcher.launch(" ")

    assert not result.success
    assert "specify an application" in result.message.lower()


def test_target_matching_normalizes_whitespace_and_case():
    calls = []
    launcher = ApplicationLauncher(
        applications={"file explorer": ("explorer.exe",)},
        runner=lambda command, **kwargs: calls.append(command),
    )

    result = launcher.launch(" FILE   EXPLORER ")

    assert result.success
    assert calls == [["explorer.exe"]]


def test_runner_os_error_is_reported():
    def failing_runner(*args, **kwargs):
        raise OSError("program not found")

    launcher = ApplicationLauncher(
        applications={"notepad": ("notepad.exe",)},
        runner=failing_runner,
    )

    result = launcher.launch("notepad")

    assert not result.success
    assert "could not launch" in result.message.lower()


def test_available_apps_are_sorted():
    launcher = ApplicationLauncher(
        applications={"zeta": ("z.exe",), "alpha": ("a.exe",)},
        runner=lambda *args, **kwargs: None,
    )

    assert launcher.available_applications == ("alpha", "zeta")
