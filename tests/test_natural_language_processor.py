"""Tests for VisionX natural-language command processor."""

import pytest
from app.ai.natural_language_processor import NaturalLanguageCommandProcessor


@pytest.fixture
def processor():
    return NaturalLanguageCommandProcessor()


def test_processes_plain_command(processor):
    result = processor.process("open calculator")
    assert result.intent == "launch_app"
    assert result.target == "calculator"


def test_removes_visionx_wake_prefix(processor):
    result = processor.process("Hey VisionX, please open Notepad.")
    assert result.intent == "launch_app"
    assert result.target == "notepad"


def test_trims_punctuation(processor):
    assert processor.process("scroll down!!!").intent == "scroll_down"


def test_case_and_spaces(processor):
    result = processor.process("  VISIONX:   TAKE A SCREENSHOT  ")
    assert result.intent == "screenshot"


def test_unknown_phrase_is_safe(processor):
    assert processor.process("make me a sandwich").intent == "unknown"


def test_rejects_non_string(processor):
    with pytest.raises(TypeError):
        processor.process(123)


def test_process_many(processor):
    results = processor.process_many(["scroll up", "scroll down"])
    assert [r.intent for r in results] == ["scroll_up", "scroll_down"]


def test_factory_creates_processor():
    from app.ai.natural_language_processor import create_natural_language_processor
    assert isinstance(create_natural_language_processor(), NaturalLanguageCommandProcessor)
