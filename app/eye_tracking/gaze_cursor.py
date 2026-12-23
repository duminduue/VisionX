"""Drive a desktop cursor from gaze points with optional smoothing."""

from __future__ import annotations

from app.eye_tracking.screen_mapper import ScreenPoint
from app.eye_tracking.calibrated_mapper import CalibratedGazeMapper
from app.control.cursor_smoother import CursorSmoother


class GazeCursor:
    """Convert gaze samples to smoothed screen cursor positions."""

    def __init__(
        self,
        mapper: CalibratedGazeMapper,
        smoother: CursorSmoother | None = None,
    ) -> None:
        self.mapper = mapper
        self.smoother = smoother or CursorSmoother()
        self._enabled = True

    @property
    def enabled(self) -> bool:
        return self._enabled

    def activate(self) -> None:
        self._enabled = True

    def deactivate(self) -> None:
        self._enabled = False
        self.smoother.reset()

    def update(self, gaze_x: float, gaze_y: float) -> ScreenPoint | None:
        """Return smoothed cursor point, or None while gaze cursor is disabled."""
        if not self._enabled:
            return None
        point = self.mapper.map(gaze_x, gaze_y)
        smooth_x, smooth_y = self.smoother.smooth(point.x, point.y)
        return ScreenPoint(round(smooth_x), round(smooth_y))
