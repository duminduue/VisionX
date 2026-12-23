"""Smooth noisy cursor targets with an exponential moving average."""

from __future__ import annotations


class CursorSmoother:
    """Apply exponential smoothing to cursor pixel coordinates."""

    def __init__(self, alpha: float = 0.35) -> None:
        if not 0.0 < alpha <= 1.0:
            raise ValueError("alpha must be greater than 0 and at most 1.")
        self.alpha = alpha
        self._current: tuple[float, float] | None = None

    def reset(self) -> None:
        """Clear stored position so the next point initializes immediately."""
        self._current = None

    def smooth(self, x: int | float, y: int | float) -> tuple[int, int]:
        """Return the smoothed point rounded to integer desktop coordinates."""
        target_x, target_y = float(x), float(y)
        if self._current is None:
            self._current = (target_x, target_y)
        else:
            current_x, current_y = self._current
            self._current = (
                current_x + self.alpha * (target_x - current_x),
                current_y + self.alpha * (target_y - current_y),
            )
        return round(self._current[0]), round(self._current[1])
