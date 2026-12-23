"""Move the desktop mouse cursor using converted hand landmark coordinates."""

from __future__ import annotations

from typing import Protocol

from app.control.hand_screen_converter import HandScreenConverter


class CursorBackend(Protocol):
    """Minimal interface for a desktop cursor movement backend."""

    def move_to(self, x: int, y: int) -> None:
        """Move cursor to the given desktop pixel position."""


class CursorMover:
    """Convert hand landmark positions and send them to a cursor backend."""

    def __init__(self, converter: HandScreenConverter, backend: CursorBackend) -> None:
        self.converter = converter
        self.backend = backend

    def move_from_landmark(self, landmark_x: float, landmark_y: float) -> tuple[int, int]:
        """Move cursor from normalized landmark coordinates and return target pixels."""
        screen_x, screen_y = self.converter.convert(landmark_x, landmark_y)
        self.backend.move_to(screen_x, screen_y)
        return screen_x, screen_y
