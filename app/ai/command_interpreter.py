"""Rule-based AI command interpretation foundation for VisionX V4.0.

Designed as a safe, deterministic first layer before optional local/LLM models.
"""

from __future__ import annotations

from dataclasses import dataclass
import re


@dataclass(frozen=True)
class InterpretedCommand:
    intent: str
    target: str | None
    original_text: str
    confidence: float
    requires_confirmation: bool = False


class AICommandInterpretationEngine:
    """Interpret natural-language phrasing into a normalized command intent."""

    _rules = (
        (r"^(?:please\s+)?(?:open|launch|start)\s+(.+)$", "launch_app", 0.96),
        (r"^(?:please\s+)?(?:switch to|bring up|show)\s+(.+)$", "switch_window", 0.92),
        (r"^(?:please\s+)?(?:close|exit)\s+(?:the\s+)?(?:window|app|application)?\s*(.*)$", "close_window", 0.90),
        (r"^(?:scroll|move the page)\s+up$", "scroll_up", 0.95),
        (r"^(?:scroll|move the page)\s+down$", "scroll_down", 0.95),
        (r"^(?:take|capture)\s+(?:a\s+)?screenshot$", "screenshot", 0.98),
        (r"^(?:go\s+)?back$", "navigate_back", 0.90),
        (r"^(?:go\s+)?forward$", "navigate_forward", 0.90),
        (r"^(?:pause|stop)\s+(?:visionx|tracking|control)$", "pause_tracking", 0.92),
        (r"^(?:resume|continue)\s+(?:visionx|tracking|control)$", "resume_tracking", 0.92),
    )

    def interpret(self, text: str) -> InterpretedCommand:
        if not isinstance(text, str):
            raise TypeError("command text must be a string")
        original = text
        normalized = re.sub(r"\s+", " ", text.strip().lower())
        if not normalized:
            return InterpretedCommand("unknown", None, original, 0.0)
        for pattern, intent, confidence in self._rules:
            match = re.match(pattern, normalized)
            if match:
                target = match.group(1).strip() if match.lastindex else None
                if intent in ("launch_app", "switch_window") and not target:
                    return InterpretedCommand("unknown", None, original, 0.0)
                return InterpretedCommand(intent, target or None, original, confidence)
        return InterpretedCommand("unknown", None, original, 0.0)

    def is_confident(self, command: InterpretedCommand, threshold: float = 0.75) -> bool:
        if not 0.0 <= threshold <= 1.0:
            raise ValueError("threshold must be between 0 and 1")
        return command.intent != "unknown" and command.confidence >= threshold
