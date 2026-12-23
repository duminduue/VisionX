"""Manage whether gesture-based desktop control is active."""

from __future__ import annotations


class GestureMode:
    """Small state controller for enabling and disabling gesture input."""

    def __init__(self, active: bool = False) -> None:
        self._active = bool(active)

    @property
    def active(self) -> bool:
        return self._active

    def activate(self) -> bool:
        """Enable gesture mode; return True only when state changes."""
        changed = not self._active
        self._active = True
        return changed

    def deactivate(self) -> bool:
        """Disable gesture mode; return True only when state changes."""
        changed = self._active
        self._active = False
        return changed

    def toggle(self) -> bool:
        """Toggle active state and return the new state."""
        self._active = not self._active
        return self._active
