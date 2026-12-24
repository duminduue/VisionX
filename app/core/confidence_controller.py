"""Confidence-aware filtering for VisionX unified input events."""

from __future__ import annotations

from app.core.unified_input import InputAction, UnifiedInput


class ConfidenceController:
    """Apply minimum confidence thresholds and optional action-specific limits."""

    def __init__(
        self,
        minimum_confidence: float = 0.6,
        action_thresholds: dict[InputAction, float] | None = None,
    ) -> None:
        self._validate_threshold(minimum_confidence)
        self.minimum_confidence = minimum_confidence
        self.action_thresholds = dict(action_thresholds or {})
        for threshold in self.action_thresholds.values():
            self._validate_threshold(threshold)

    @staticmethod
    def _validate_threshold(value: float) -> None:
        if not isinstance(value, (int, float)) or not 0.0 <= value <= 1.0:
            raise ValueError("confidence threshold must be between 0 and 1")

    def threshold_for(self, event: UnifiedInput) -> float:
        return self.action_thresholds.get(event.action, self.minimum_confidence)

    def accepts(self, event: UnifiedInput) -> bool:
        return event.confidence >= self.threshold_for(event)

    def filter_events(self, events: list[UnifiedInput]) -> list[UnifiedInput]:
        return [event for event in events if self.accepts(event)]
