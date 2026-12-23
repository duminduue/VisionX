"""Normalize recognized speech into a safe, structured voice command."""

from __future__ import annotations

from dataclasses import dataclass
import re


@dataclass(frozen=True)
class VoiceCommand:
    intent: str
    target: str | None = None
    raw_text: str = ""


class VoiceCommandProcessor:
    """Parse a small explicit set of supported voice command phrases."""

    _patterns = (
        (r"^(?:open|launch|start)\s+(.+)$", "launch_app"),
        (r"^(?:switch to|show)\s+(.+)$", "switch_window"),
        (r"^(?:close|exit)\s+(?:window|app|application)?\s*(.*)$", "close_window"),
        (r"^(?:scroll up|up)$", "scroll_up"),
        (r"^(?:scroll down|down)$", "scroll_down"),
        (r"^(?:take|capture)\s+(?:a\s+)?screenshot$", "screenshot"),
        (r"^(?:go back|back)$", "navigate_back"),
        (r"^(?:go forward|forward)$", "navigate_forward"),
        (r"^(?:enable|activate|start)\s+gesture mode$", "gesture_on"),
        (r"^(?:disable|deactivate|stop)\s+gesture mode$", "gesture_off"),
        (r"^(?:enable|activate|start)\s+eye tracking$", "eye_tracking_on"),
        (r"^(?:disable|deactivate|stop)\s+eye tracking$", "eye_tracking_off"),
        (r"^(?:stop tracking|pause tracking)$", "stop_tracking"),
    )

    def process(self, text: str) -> VoiceCommand:
        raw = text
        normalized = re.sub(r"\s+", " ", text.strip().lower())
        if not normalized:
            return VoiceCommand("unknown", raw_text=raw)
        for pattern, intent in self._patterns:
            match = re.match(pattern, normalized)
            if match:
                target = match.group(1).strip() if match.lastindex else None
                return VoiceCommand(intent, target or None, raw_text=raw)
        return VoiceCommand("unknown", raw_text=raw)
