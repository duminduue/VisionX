"""Tests for voice command phrase processing."""

import pytest

from app.voice.command_processor import VoiceCommandProcessor


@pytest.mark.parametrize("phrase,intent,target", [
    ("open calculator", "launch_app", "calculator"),
    ("Launch Notepad", "launch_app", "notepad"),
    ("switch to browser", "switch_window", "browser"),
    ("close window", "close_window", None),
    ("scroll up", "scroll_up", None),
    ("scroll down", "scroll_down", None),
    ("take a screenshot", "screenshot", None),
    ("go back", "navigate_back", None),
    ("go forward", "navigate_forward", None),
    ("activate gesture mode", "gesture_on", None),
    ("stop eye tracking", "eye_tracking_off", None),
    ("stop tracking", "stop_tracking", None),
])
def test_supported_command_phrases(phrase, intent, target):
    command = VoiceCommandProcessor().process(phrase)
    assert command.intent == intent
    assert command.target == target


def test_unknown_phrase_returns_unknown():
    assert VoiceCommandProcessor().process("tell me a joke").intent == "unknown"


def test_empty_phrase_returns_unknown():
    assert VoiceCommandProcessor().process("   ").intent == "unknown"


def test_raw_text_is_preserved():
    text = "  Open Calculator  "
    assert VoiceCommandProcessor().process(text).raw_text == text


def test_extra_spaces_are_normalized():
    command = VoiceCommandProcessor().process("open    calculator")
    assert command.intent == "launch_app"
    assert command.target == "calculator"
