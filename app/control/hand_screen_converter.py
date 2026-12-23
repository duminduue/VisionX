"""Convert hand landmarks into bounded desktop cursor coordinates.

This module composes normalized landmark input with CursorMapper, and provides
an optional camera-frame crop region to make hand movement use the screen area.
"""

from __future__ import annotations

from dataclasses import dataclass

from app.control.cursor_mapper import CursorMapper


@dataclass(frozen=True)
class MappingRegion:
    """Normalized active area within the camera image."""

    left: float = 0.10
    top: float = 0.10
    right: float = 0.90
    bottom: float = 0.90

    def validate(self) -> None:
        if not (0 <= self.left < self.right <= 1):
            raise ValueError("Region left/right must satisfy 0 <= left < right <= 1.")
        if not (0 <= self.top < self.bottom <= 1):
            raise ValueError("Region top/bottom must satisfy 0 <= top < bottom <= 1.")


class HandScreenConverter:
    """Convert a hand landmark point from camera-normalized space to screen pixels."""

    def __init__(
        self,
        screen_width: int,
        screen_height: int,
        region: MappingRegion | None = None,
    ) -> None:
        self.region = region or MappingRegion()
        self.region.validate()
        self.mapper = CursorMapper(screen_width, screen_height, margin=0)

    def convert(self, landmark_x: float, landmark_y: float) -> tuple[int, int]:
        """Convert landmark coordinates using the active camera mapping region."""
        if not 0 <= landmark_x <= 1 or not 0 <= landmark_y <= 1:
            raise ValueError("Landmark coordinates must be normalized between 0 and 1.")

        relative_x = (landmark_x - self.region.left) / (self.region.right - self.region.left)
        relative_y = (landmark_y - self.region.top) / (self.region.bottom - self.region.top)
        relative_x = min(1.0, max(0.0, relative_x))
        relative_y = min(1.0, max(0.0, relative_y))
        return self.mapper.map_coordinates(relative_x, relative_y)
