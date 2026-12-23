"""Tests for voice command intent classification."""

import pytest

from app.voice.command_processor import VoiceCommand
from app.voice.command_classifier import VoiceCommandClassifier


@pytest.mark.parametrize("intent,category", [
    ("launch_app", "application"),
    ("switch_window", "window"),
    ("close_window", "window"),
    ("scroll_up", "navigation"),
    ("scroll_down", "navigation"),
    ("navigate_back", "navigation"),
    ("navigate_forward", "navigation"),
    ("screenshot", "system"),
    ("gesture_on", "tracking"),
    ("gesture_off", "tracking"),
    ("eye_tracking_on", "tracking"),
    ("eye_tracking_off", "tracking"),
    ("stop_tracking", "tracking"),
])
def test_known_intents_are_classified(intent, category):
    result = VoiceCommandClassifier().classify(VoiceCommand(intent, raw_text=intent))
    assert result.category == category
    assert result.supported


def test_unknown_intent_is_unsupported():
    result = VoiceCommandClassifier().classify(VoiceCommand("unknown"))
    assert result.category == "unknown"
    assert not result.supported


def test_launch_without_target_is_not_supported():
    result = VoiceCommandClassifier().classify(VoiceCommand("launch_app"))
    assert not result.supported
    assert result.requires_target


def test_launch_with_target_is_supported():
    result = VoiceCommandClassifier().classify(VoiceCommand("launch_app", target="calculator"))
    assert result.supported
