"""Pause and resume gesture tracking without losing mode configuration."""

from __future__ import annotations


class TrackingPause:
    """Track paused state and expose whether processing should run."""

    def __init__(self, paused: bool = False) -> None:
        self._paused = bool(paused)

    @property
    def paused(self) -> bool:
        return self._paused

    @property
    def should_process(self) -> bool:
        return not self._paused

    def pause(self) -> bool:
        """Pause processing; return True if state changed."""
        changed = not self._paused
        self._paused = True
        return changed

    def resume(self) -> bool:
        """Resume processing; return True if state changed."""
        changed = self._paused
        self._paused = False
        return changed

    def toggle(self) -> bool:
        """Toggle pause state and return the new paused state."""
        self._paused = not self._paused
        return self._paused
