"""Convert vertical gaze movement into scroll commands."""

from __future__ import annotations


class EyeScroller:
    """Detect vertical gaze displacement and emit scroll steps."""

    def __init__(self, threshold: float = 0.08, scroll_amount: int = 3) -> None:
        if threshold <= 0:
            raise ValueError("threshold must be positive.")
        if scroll_amount <= 0:
            raise ValueError("scroll_amount must be positive.")
        self.threshold = float(threshold)
        self.scroll_amount = int(scroll_amount)
        self._baseline: float | None = None

    def update(self, gaze_y: float) -> int:
        """Return scroll delta: positive down, negative up, zero no action."""
        value = float(gaze_y)
        if not 0.0 <= value <= 1.0:
            raise ValueError("gaze_y must be normalized between 0 and 1.")
        if self._baseline is None:
            self._baseline = value
            return 0
        delta = value - self._baseline
        if abs(delta) < self.threshold:
            return 0
        self._baseline = value
        return self.scroll_amount if delta > 0 else -self.scroll_amount

    def reset(self) -> None:
        """Forget the baseline before resuming eye scrolling."""
        self._baseline = None
