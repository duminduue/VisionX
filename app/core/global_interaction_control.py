"""Global pause, resume, and emergency stop for VisionX input processing."""

from __future__ import annotations

from app.core.interaction_mode_manager import InteractionModeManager
from app.core.unified_input import InputAction, UnifiedInput


class GlobalInteractionControl:
    """Central control gate for unified input event processing."""

    def __init__(self, mode_manager: InteractionModeManager) -> None:
        self.mode_manager = mode_manager
        self._emergency_stopped = False

    @property
    def is_emergency_stopped(self) -> bool:
        return self._emergency_stopped

    def pause(self) -> None:
        if not self._emergency_stopped:
            self.mode_manager.pause()

    def resume(self) -> bool:
        if self._emergency_stopped:
            return False
        self.mode_manager.resume()
        return True

    def emergency_stop(self) -> None:
        self._emergency_stopped = True
        self.mode_manager.pause()

    def reset_emergency_stop(self) -> bool:
        """Explicitly clear emergency stop; leaves interaction paused."""
        if not self._emergency_stopped:
            return False
        self._emergency_stopped = False
        return True

    def allows(self, event: UnifiedInput) -> bool:
        if self._emergency_stopped:
            return False
        if event.action is InputAction.STOP:
            return True
        if event.action in {InputAction.PAUSE, InputAction.RESUME}:
            return True
        return not self.mode_manager.is_paused
