"""Confidence and availability driven interaction mode switching."""

from __future__ import annotations

from app.core.interaction_mode_manager import InteractionMode, InteractionModeManager


class IntelligentModeSwitcher:
    """Switch modes only when a valid candidate is sufficiently confident."""

    SOURCE_TO_MODE = {
        "gesture": InteractionMode.GESTURE,
        "eye_tracking": InteractionMode.EYE_TRACKING,
        "voice": InteractionMode.VOICE,
        "facial_tracking": InteractionMode.FACIAL_TRACKING,
        "multimodal": InteractionMode.MULTIMODAL,
    }

    def __init__(
        self,
        mode_manager: InteractionModeManager,
        minimum_confidence: float = 0.75,
    ) -> None:
        if not 0.0 <= minimum_confidence <= 1.0:
            raise ValueError("minimum_confidence must be between 0 and 1")
        self.mode_manager = mode_manager
        self.minimum_confidence = minimum_confidence

    def switch(self, candidate: str, confidence: float, available: bool = True) -> bool:
        mode = self.SOURCE_TO_MODE.get(candidate.strip().lower()) if candidate else None
        if mode is None or not available or confidence < self.minimum_confidence:
            return False
        self.mode_manager.set_mode(mode)
        return True

    def switch_to_best(self, candidates: dict[str, float], available_modes: set[str]) -> bool:
        eligible = [
            (name, confidence)
            for name, confidence in candidates.items()
            if name.strip().lower() in available_modes
            and confidence >= self.minimum_confidence
            and name.strip().lower() in self.SOURCE_TO_MODE
        ]
        if not eligible:
            return False
        name, confidence = max(eligible, key=lambda item: item[1])
        return self.switch(name, confidence, available=True)
