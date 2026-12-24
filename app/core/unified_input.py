"""Shared data structures for VisionX multimodal input signals."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from time import monotonic
from typing import Any


class InputSource(str, Enum):
    GESTURE = "gesture"
    EYE_TRACKING = "eye_tracking"
    VOICE = "voice"
    FACIAL_TRACKING = "facial_tracking"


class InputAction(str, Enum):
    MOVE_CURSOR = "move_cursor"
    LEFT_CLICK = "left_click"
    RIGHT_CLICK = "right_click"
    DOUBLE_CLICK = "double_click"
    SCROLL = "scroll"
    KEY_COMMAND = "key_command"
    MODE_CONTROL = "mode_control"
    PAUSE = "pause"
    RESUME = "resume"
    STOP = "stop"
    NONE = "none"


@dataclass(frozen=True)
class UnifiedInput:
    """Normalized input event emitted by any VisionX modality."""

    source: InputSource
    action: InputAction
    timestamp: float = field(default_factory=monotonic)
    confidence: float = 1.0
    payload: dict[str, Any] = field(default_factory=dict)
    command_id: str | None = None

    def __post_init__(self) -> None:
        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError("confidence must be between 0.0 and 1.0")
        if self.timestamp < 0:
            raise ValueError("timestamp cannot be negative")
        if not isinstance(self.payload, dict):
            raise TypeError("payload must be a dictionary")

    @property
    def is_actionable(self) -> bool:
        return self.action is not InputAction.NONE

    def with_confidence(self, confidence: float) -> "UnifiedInput":
        """Return a copy with updated confidence while preserving event data."""
        return UnifiedInput(
            source=self.source,
            action=self.action,
            timestamp=self.timestamp,
            confidence=confidence,
            payload=self.payload.copy(),
            command_id=self.command_id,
        )
