"""Manage virtual mouse drag-and-drop state."""

from __future__ import annotations


class DragController:
    """Track drag state and emit backend button transitions."""

    def __init__(self, backend) -> None:
        if not callable(getattr(backend, "mouse_down", None)):
            raise TypeError("Backend must provide mouse_down().")
        if not callable(getattr(backend, "mouse_up", None)):
            raise TypeError("Backend must provide mouse_up().")
        self._backend = backend
        self._dragging = False

    @property
    def dragging(self) -> bool:
        return self._dragging

    def start_drag(self) -> bool:
        """Start dragging once; return False if already active."""
        if self._dragging:
            return False
        self._backend.mouse_down()
        self._dragging = True
        return True

    def stop_drag(self) -> bool:
        """Stop active dragging; return False if not active."""
        if not self._dragging:
            return False
        self._backend.mouse_up()
        self._dragging = False
        return True

    def cancel(self) -> bool:
        """Safely release the mouse button if a drag is active."""
        return self.stop_drag()
