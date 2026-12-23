"""Pause and resume eye tracking without changing activation state."""

from __future__ import annotations


class EyeTrackingPause:
    """Small pause controller suitable for UI buttons or hotkeys."""

    def __init__(self, paused: bool = False) -> None:
        self._paused = bool(paused)

    @property
    def paused(self) -> bool:
        return self._paused

    @property
    def should_process(self) -> bool:
        return not self._paused

    def pause(self) -> None:
        self._paused = True

    def resume(self) -> None:
        self._paused = False

    def toggle(self) -> bool:
        """Toggle pause state and return True when processing is enabled."""
        self._paused = not self._paused
        return not self._paused
