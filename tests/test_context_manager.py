"""Tests for VisionX context-aware command interpretation."""

import pytest
from app.ai.context_manager import InteractionContext, ContextAwareCommandInterpreter


@pytest.fixture
def interpreter():
    return ContextAwareCommandInterpreter(InteractionContext(active_application="calculator", active_window="Calculator"))


def test_resolves_current_app_reference(interpreter):
    assert interpreter.resolve_target("it") == "calculator"
    assert interpreter.resolve_target("the app") == "calculator"


def test_resolves_current_window_reference(interpreter):
    assert interpreter.resolve_target("that window") == "Calculator"


def test_resolves_previous_app(interpreter):
    interpreter.record_command("open browser", intent="launch_app", target="browser")
    assert interpreter.resolve_target("last app") == "browser"


def test_keeps_explicit_target(interpreter):
    assert interpreter.resolve_target("Notepad") == "Notepad"


def test_empty_target_returns_none(interpreter):
    assert interpreter.resolve_target(" ") is None


def test_updates_context_fields(interpreter):
    interpreter.update_context(active_application="browser", active_window="Chrome")
    assert interpreter.context.active_application == "browser"
    assert interpreter.context.active_window == "Chrome"


def test_records_recent_commands(interpreter):
    for i in range(12):
        interpreter.record_command(f"command {i}")
    assert len(interpreter.context.recent_commands) == 10
    assert interpreter.context.recent_commands[-1] == "command 11"


def test_factory_creates_interpreter():
    from app.ai.context_manager import create_context_aware_interpreter
    assert isinstance(create_context_aware_interpreter(), ContextAwareCommandInterpreter)
