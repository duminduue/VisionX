"""Convert hand movement into virtual mouse wheel scrolling."""

from __future__ import annotations


class AirScroller:
    """Generate discrete scroll steps from vertical hand movement."""

    def __init__(self, threshold: float = 0.04, scroll_amount: int = 120) -> None:
        if threshold <= 0:
            raise ValueError("Threshold must be positive.")
        if scroll_amount <= 0:
            raise ValueError("Scroll amount must be positive.")
        self.threshold = float(threshold)
        self.scroll_amount = int(scroll_amount)
        self._anchor_y: float | None = None

    def update(self, y: float) -> int:
        """Return scroll delta: positive up, negative down, zero otherwise."""
        if not 0.0 <= y <= 1.0:
            raise ValueError("Normalized y must be between 0 and 1.")
        if self._anchor_y is None:
            self._anchor_y = y
            return 0

        delta = self._anchor_y - y
        if abs(delta) < self.threshold:
            return 0

        steps = int(abs(delta) / self.threshold)
        scroll = steps * self.scroll_amount
        self._anchor_y = y
        return scroll if delta > 0 else -scroll

    def reset(self) -> None:
        """Clear anchor position, restarting scroll tracking."""
        self._anchor_y = None
