"""Tests for VisionX AI command interpretation engine."""

import pytest

from app.ai.command_interpreter import AICommandInterpretationEngine, InterpretedCommand


@pytest.fixture
def engine():
    return AICommandInterpretationEngine()


def test_interprets_launch_command(engine):
    result = engine.interpret("Please launch Calculator")
    assert result.intent == "launch_app"
    assert result.target == "calculator"
    assert result.confidence > 0.9


def test_interprets_switch_window(engine):
    result = engine.interpret("bring up browser")
    assert result.intent == "switch_window"
    assert result.target == "browser"


def test_interprets_scroll_synonyms(engine):
    assert engine.interpret("move the page down").intent == "scroll_down"
    assert engine.interpret("scroll up").intent == "scroll_up"


def test_interprets_screenshot(engine):
    assert engine.interpret("capture a screenshot").intent == "screenshot"


def test_interprets_pause_and_resume(engine):
    assert engine.interpret("pause tracking").intent == "pause_tracking"
    assert engine.interpret("continue visionx").intent == "resume_tracking"


def test_normalizes_whitespace_and_case(engine):
    result = engine.interpret("  OPEN   Notepad  ")
    assert result.intent == "launch_app"
    assert result.target == "notepad"


def test_unknown_command_is_safe(engine):
    result = engine.interpret("do something magical")
    assert result.intent == "unknown"
    assert result.confidence == 0.0
    assert not engine.is_confident(result)


def test_empty_command_is_unknown(engine):
    assert engine.interpret(" ").intent == "unknown"


def test_rejects_non_string(engine):
    with pytest.raises(TypeError):
        engine.interpret(None)


def test_confidence_threshold_validation(engine):
    command = InterpretedCommand("screenshot", None, "screenshot", 0.98)
    assert engine.is_confident(command)
    assert not engine.is_confident(command, 0.99)
    with pytest.raises(ValueError):
        engine.is_confident(command, 1.1)
