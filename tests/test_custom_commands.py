"""Tests for VisionX custom command aliases."""

import pytest
from app.ai.custom_commands import CustomCommandRegistry


@pytest.fixture
def registry():
    return CustomCommandRegistry()


def test_add_and_resolve_custom_command(registry):
    registry.add("open my editor", "launch_code")
    assert registry.resolve("open my editor") == "launch_code"


def test_resolves_case_and_whitespace_insensitively(registry):
    registry.add("  Open   My Editor ", "launch_code")
    assert registry.resolve("open my editor") == "launch_code"


def test_unknown_command_returns_none(registry):
    assert registry.resolve("not configured") is None


def test_rejects_empty_phrase(registry):
    with pytest.raises(ValueError):
        registry.add(" ", "launch_code")


def test_rejects_empty_action(registry):
    with pytest.raises(ValueError):
        registry.add("open editor", " ")


def test_replaces_existing_alias(registry):
    registry.add("open editor", "launch_code")
    registry.add("open editor", "launch_notepad")
    assert registry.resolve("open editor") == "launch_notepad"


def test_remove_command(registry):
    registry.add("open editor", "launch_code")
    assert registry.remove("open editor") is True
    assert registry.resolve("open editor") is None


def test_remove_missing_command_returns_false(registry):
    assert registry.remove("missing") is False


def test_list_commands_returns_copy(registry):
    registry.add("open editor", "launch_code")
    commands = registry.list_commands()
    commands.clear()
    assert registry.resolve("open editor") == "launch_code"


def test_clear_registry(registry):
    registry.add("open editor", "launch_code")
    registry.clear()
    assert registry.list_commands() == {}
