"""Detect eye blinks from normalized eye aspect ratio samples."""

from __future__ import annotations


class BlinkDetector:
    """Detect a blink when both eyes close then reopen."""

    def __init__(self, closed_threshold: float = 0.20, open_threshold: float = 0.24) -> None:
        if closed_threshold <= 0:
            raise ValueError("closed_threshold must be positive.")
        if open_threshold <= closed_threshold:
            raise ValueError("open_threshold must exceed closed_threshold.")
        self.closed_threshold = float(closed_threshold)
        self.open_threshold = float(open_threshold)
        self._was_closed = False

    def update(self, left_ear: float, right_ear: float) -> bool:
        """Return True once on reopening after both eyes were detected closed."""
        left = float(left_ear)
        right = float(right_ear)
        if left < 0 or right < 0:
            raise ValueError("eye aspect ratios cannot be negative.")
        if left <= self.closed_threshold and right <= self.closed_threshold:
            self._was_closed = True
            return False
        if (
            self._was_closed
            and left >= self.open_threshold
            and right >= self.open_threshold
        ):
            self._was_closed = False
            return True
        return False

    def reset(self) -> None:
        """Clear pending closed-eye state."""
        self._was_closed = False
