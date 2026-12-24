"""Priority ordering for VisionX unified input events."""

from __future__ import annotations

from app.core.unified_input import InputAction, InputSource, UnifiedInput


class InputPriority:
    """Assign deterministic priorities to input sources and safety actions."""

    SOURCE_PRIORITY = {
        InputSource.GESTURE: 10,
        InputSource.EYE_TRACKING: 20,
        InputSource.FACIAL_TRACKING: 30,
        InputSource.VOICE: 40,
    }
    SAFETY_ACTIONS = {InputAction.PAUSE, InputAction.RESUME, InputAction.STOP}

    @classmethod
    def score(cls, event: UnifiedInput) -> int:
        source_score = cls.SOURCE_PRIORITY.get(event.source, 0)
        if event.action in cls.SAFETY_ACTIONS:
            return 1000 + source_score
        return source_score

    @classmethod
    def choose(cls, events: list[UnifiedInput]) -> UnifiedInput | None:
        """Return highest-priority event; stable input order breaks ties."""
        if not events:
            return None
        return max(events, key=cls.score)
