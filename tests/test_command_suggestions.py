"""Tests for VisionX AI command suggestions."""

import pytest
from app.ai.command_suggestions import CommandSuggestionEngine


def test_returns_default_idle_suggestions():
    assert "start tracking" in CommandSuggestionEngine().suggest("idle")


def test_returns_context_specific_suggestions():
    assert CommandSuggestionEngine().suggest("paused")[0] == "resume tracking"


def test_context_is_case_insensitive():
    assert CommandSuggestionEngine().suggest("PAUSED") == CommandSuggestionEngine().suggest("paused")


def test_unknown_context_falls_back_to_idle():
    assert CommandSuggestionEngine().suggest("unknown") == CommandSuggestionEngine().suggest("idle")


def test_limits_number_of_suggestions():
    assert len(CommandSuggestionEngine().suggest("idle", limit=2)) == 2


def test_non_positive_limit_returns_empty():
    assert CommandSuggestionEngine().suggest("idle", limit=0) == ()


def test_custom_suggestions_can_be_added():
    engine = CommandSuggestionEngine()
    engine.set_suggestions("custom", ["run demo", "show help"])
    assert engine.suggest("custom") == ("run demo", "show help")


def test_rejects_empty_context():
    with pytest.raises(ValueError):
        CommandSuggestionEngine().set_suggestions(" ", ["help"])


def test_ignores_empty_suggestion_strings():
    engine = CommandSuggestionEngine()
    engine.set_suggestions("custom", ["", "  ", "help"])
    assert engine.suggest("custom") == ("help",)


def test_custom_suggestions_can_be_passed_to_factory():
    engine = CommandSuggestionEngine({"custom": ["launch demo"]})
    assert engine.suggest("custom") == ("launch demo",)
