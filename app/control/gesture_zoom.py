"""Convert hand distance changes into zoom in/out commands."""

from __future__ import annotations


class GestureZoom:
    """Detect pinch-distance changes and emit discrete zoom steps."""

    def __init__(self, threshold: float = 0.08, step: int = 1) -> None:
        if threshold <= 0:
            raise ValueError("Threshold must be positive.")
        if step <= 0:
            raise ValueError("Zoom step must be positive.")
        self.threshold = float(threshold)
        self.step = int(step)
        self._baseline: float | None = None

    def update(self, distance: float) -> int:
        """Return +step for zoom in, -step for zoom out, or 0."""
        if distance < 0:
            raise ValueError("Distance must be non-negative.")
        if self._baseline is None:
            self._baseline = distance
            return 0

        change = distance - self._baseline
        if abs(change) < self.threshold:
            return 0

        self._baseline = distance
        return self.step if change > 0 else -self.step

    def reset(self) -> None:
        """Clear baseline before starting a new zoom gesture."""
        self._baseline = None
