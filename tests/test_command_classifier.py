"""Tests for voice command intent classification."""

import pytest

from app.voice.command_processor import VoiceCommand
from app.voice.command_classifier import VoiceCommandClassifier


@pytest.mark.parametrize("intent,category,target", [
    ("launch_app", "application", "calculator"),
    ("switch_window", "window", "browser"),
    ("close_window", "window", None),
    ("scroll_up", "navigation", None),
    ("scroll_down", "navigation", None),
    ("navigate_back", "navigation", None),
    ("navigate_forward", "navigation", None),
    ("screenshot", "system", None),
    ("gesture_on", "tracking", None),
    ("gesture_off", "tracking", None),
    ("eye_tracking_on", "tracking", None),
    ("eye_tracking_off", "tracking", None),
    ("stop_tracking", "tracking", None),
])
def test_known_intents_are_classified(intent, category, target):
    result = VoiceCommandClassifier().classify(
        VoiceCommand(intent, target=target, raw_text=intent)
    )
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


def test_switch_window_without_target_is_not_supported():
    result = VoiceCommandClassifier().classify(VoiceCommand("switch_window"))
    assert not result.supported
    assert result.requires_target
