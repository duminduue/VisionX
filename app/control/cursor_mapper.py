"""Map normalized hand landmark coordinates into desktop screen coordinates."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ScreenSize:
    """Desktop screen dimensions in pixels."""

    width: int
    height: int


class CursorMapper:
    """Convert normalized MediaPipe landmark positions to screen pixels."""

    def __init__(self, screen_width: int, screen_height: int, margin: float = 0.05) -> None:
        if screen_width <= 0 or screen_height <= 0:
            raise ValueError("Screen width and height must be positive.")
        if not 0 <= margin < 0.5:
            raise ValueError("Margin must be between 0 and 0.5.")
        self.screen = ScreenSize(screen_width, screen_height)
        self.margin = margin

    def map_coordinates(self, x: float, y: float) -> tuple[int, int]:
        """Map normalized [0..1] camera coordinates to bounded screen pixels."""
        if not 0.0 <= x <= 1.0 or not 0.0 <= y <= 1.0:
            raise ValueError("Normalized landmark coordinates must be in [0, 1].")

        usable = 1.0 - 2.0 * self.margin
        mapped_x = (x - self.margin) / usable
        mapped_y = (y - self.margin) / usable
        mapped_x = min(1.0, max(0.0, mapped_x))
        mapped_y = min(1.0, max(0.0, mapped_y))

        screen_x = round(mapped_x * (self.screen.width - 1))
        screen_y = round(mapped_y * (self.screen.height - 1))
        return screen_x, screen_y
