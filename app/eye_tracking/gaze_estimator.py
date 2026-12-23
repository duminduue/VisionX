"""Estimate gaze direction from normalized iris and eye-region coordinates."""

from __future__ import annotations

from dataclasses import dataclass

from app.eye_tracking.iris_detector import IrisPosition
from app.eye_tracking.eye_region_detector import EyeRegion


@dataclass(frozen=True)
class GazeDirection:
    """Relative horizontal and vertical gaze position, normalized to 0..1."""

    horizontal: float
    vertical: float


class GazeEstimator:
    """Estimate iris position within eye bounds as a basic gaze direction."""

    def __init__(self, margin: float = 0.0) -> None:
        if not 0.0 <= margin < 0.5:
            raise ValueError("margin must be in [0, 0.5).")
        self.margin = margin

    def estimate(self, iris: IrisPosition, eye: EyeRegion) -> GazeDirection:
        """Return relative iris location within the eye box, clamped to 0..1."""
        usable_width = eye.width * (1.0 - 2.0 * self.margin)
        usable_height = eye.height * (1.0 - 2.0 * self.margin)
        if usable_width <= 0 or usable_height <= 0:
            raise ValueError("eye region must have positive usable dimensions.")
        x_start = eye.x_min + eye.width * self.margin
        y_start = eye.y_min + eye.height * self.margin
        horizontal = (iris.center_x - x_start) / usable_width
        vertical = (iris.center_y - y_start) / usable_height
        return GazeDirection(
            horizontal=max(0.0, min(1.0, horizontal)),
            vertical=max(0.0, min(1.0, vertical)),
        )
