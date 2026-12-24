"""Manage active interaction modes for VisionX."""

from __future__ import annotations

from enum import Enum


class InteractionMode(str, Enum):
    GESTURE = "gesture"
    EYE_TRACKING = "eye_tracking"
    VOICE = "voice"
    FACIAL_TRACKING = "facial_tracking"
    MULTIMODAL = "multimodal"
    PAUSED = "paused"


class InteractionModeManager:
    """Small deterministic mode manager with pause/resume support."""

    def __init__(self, initial_mode: InteractionMode = InteractionMode.GESTURE) -> None:
        if not isinstance(initial_mode, InteractionMode):
            raise ValueError("initial_mode must be an InteractionMode")
        self._mode = initial_mode
        self._previous_mode: InteractionMode | None = None

    @property
    def current_mode(self) -> InteractionMode:
        return self._mode

    @property
    def is_paused(self) -> bool:
        return self._mode is InteractionMode.PAUSED

    def set_mode(self, mode: InteractionMode) -> InteractionMode:
        if not isinstance(mode, InteractionMode):
            raise ValueError("mode must be an InteractionMode")
        if mode is InteractionMode.PAUSED:
            return self.pause()
        self._mode = mode
        self._previous_mode = None
        return self._mode

    def pause(self) -> InteractionMode:
        if not self.is_paused:
            self._previous_mode = self._mode
            self._mode = InteractionMode.PAUSED
        return self._mode

    def resume(self) -> InteractionMode:
        if self.is_paused:
            self._mode = self._previous_mode or InteractionMode.GESTURE
            self._previous_mode = None
        return self._mode

    def is_source_enabled(self, source_name: str) -> bool:
        if self.is_paused:
            return False
        if self._mode is InteractionMode.MULTIMODAL:
            return source_name.strip().lower() in {
                "gesture", "eye_tracking", "voice", "facial_tracking"
            }
        return source_name.strip().lower() == self._mode.value
