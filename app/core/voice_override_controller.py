"""Voice override controller for multimodal VisionX interactions."""

from __future__ import annotations

from app.core.unified_input import InputAction, InputSource, UnifiedInput


class VoiceOverrideController:
    """Allow high-confidence voice commands to supersede active input events."""

    def __init__(self, minimum_confidence: float = 0.7) -> None:
        if not isinstance(minimum_confidence, (int, float)) or not 0.0 <= minimum_confidence <= 1.0:
            raise ValueError("minimum_confidence must be between 0 and 1")
        self.minimum_confidence = minimum_confidence

    def is_override(self, event: UnifiedInput) -> bool:
        return (
            event.source is InputSource.VOICE
            and event.action is not InputAction.NONE
            and event.confidence >= self.minimum_confidence
        )

    def select(self, voice_event: UnifiedInput | None, current_event: UnifiedInput | None) -> UnifiedInput | None:
        if voice_event is not None and self.is_override(voice_event):
            return voice_event
        return current_event

    def can_interrupt(self, event: UnifiedInput) -> bool:
        return self.is_override(event) and event.action in {
            InputAction.PAUSE,
            InputAction.RESUME,
            InputAction.STOP,
            InputAction.MODE_CONTROL,
        }
