"""Activation and pause state for eye tracking."""

from __future__ import annotations


class EyeTrackingMode:
    """Track whether eye control is enabled and currently processing."""

    def __init__(self, active: bool = False, paused: bool = False) -> None:
        self._active = bool(active)
        self._paused = bool(paused)

    @property
    def active(self) -> bool:
        return self._active

    @property
    def paused(self) -> bool:
        return self._paused

    @property
    def should_process(self) -> bool:
        return self._active and not self._paused

    def activate(self) -> None:
        self._active = True
        self._paused = False

    def deactivate(self) -> None:
        self._active = False
        self._paused = False

    def pause(self) -> None:
        if self._active:
            self._paused = True

    def resume(self) -> None:
        if self._active:
            self._paused = False

    def toggle(self) -> bool:
        """Toggle active state and return the resulting state."""
        if self._active:
            self.deactivate()
        else:
            self.activate()
        return self._active
