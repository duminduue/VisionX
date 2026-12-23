"""Classify parsed voice command intents into operational categories."""

from __future__ import annotations

from dataclasses import dataclass

from app.voice.command_processor import VoiceCommand


@dataclass(frozen=True)
class CommandClassification:
    category: str
    supported: bool
    requires_target: bool = False


class VoiceCommandClassifier:
    """Group command intents for downstream dispatch and safety checks."""

    _categories = {
        "launch_app": ("application", True),
        "switch_window": ("window", True),
        "close_window": ("window", False),
        "scroll_up": ("navigation", False),
        "scroll_down": ("navigation", False),
        "screenshot": ("system", False),
        "navigate_back": ("navigation", False),
        "navigate_forward": ("navigation", False),
        "gesture_on": ("tracking", False),
        "gesture_off": ("tracking", False),
        "eye_tracking_on": ("tracking", False),
        "eye_tracking_off": ("tracking", False),
        "stop_tracking": ("tracking", False),
    }

    def classify(self, command: VoiceCommand) -> CommandClassification:
        data = self._categories.get(command.intent)
        if data is None:
            return CommandClassification("unknown", False)
        category, requires_target = data
        supported = not (requires_target and not command.target)
        return CommandClassification(category, supported, requires_target)
