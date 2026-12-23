"""Map normalized gaze direction to desktop screen pixel coordinates."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ScreenPoint:
    """Desktop cursor point in pixels."""

    x: int
    y: int


class GazeScreenMapper:
    """Map normalized gaze values (0..1) onto screen dimensions."""

    def __init__(self, screen_width: int, screen_height: int, margin: float = 0.0) -> None:
        if screen_width <= 0 or screen_height <= 0:
            raise ValueError("screen dimensions must be positive.")
        if not 0.0 <= margin < 0.5:
            raise ValueError("margin must be in [0, 0.5).")
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.margin = margin

    @staticmethod
    def _normalize(value: float) -> float:
        value = float(value)
        if not 0.0 <= value <= 1.0:
            raise ValueError("gaze coordinates must be normalized between 0 and 1.")
        return value

    def map(self, horizontal: float, vertical: float) -> ScreenPoint:
        """Convert normalized gaze position to bounded desktop coordinates."""
        x = self._normalize(horizontal)
        y = self._normalize(vertical)
        span_x = self.screen_width - 1
        span_y = self.screen_height - 1
        usable_x = span_x * (1.0 - 2.0 * self.margin)
        usable_y = span_y * (1.0 - 2.0 * self.margin)
        pixel_x = round(span_x * self.margin + x * usable_x)
        pixel_y = round(span_y * self.margin + y * usable_y)
        return ScreenPoint(
            x=max(0, min(span_x, pixel_x)),
            y=max(0, min(span_y, pixel_y)),
        )
