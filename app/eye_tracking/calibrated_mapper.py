"""Map gaze estimates to desktop coordinates using a personalized profile."""

from __future__ import annotations

from app.eye_tracking.calibration import CalibrationProfile
from app.eye_tracking.screen_mapper import GazeScreenMapper, ScreenPoint


class CalibratedGazeMapper:
    """Normalize gaze against calibration bounds before screen mapping."""

    def __init__(
        self,
        profile: CalibrationProfile,
        screen_width: int,
        screen_height: int,
        margin: float = 0.0,
    ) -> None:
        if profile.max_x <= profile.min_x or profile.max_y <= profile.min_y:
            raise ValueError("calibration profile must span both gaze axes.")
        self.profile = profile
        self._mapper = GazeScreenMapper(screen_width, screen_height, margin)

    def map(self, gaze_x: float, gaze_y: float) -> ScreenPoint:
        """Map measured normalized gaze values into calibrated screen pixels."""
        if not 0.0 <= gaze_x <= 1.0 or not 0.0 <= gaze_y <= 1.0:
            raise ValueError("gaze values must be normalized between 0 and 1.")
        normalized_x = (gaze_x - self.profile.min_x) / (
            self.profile.max_x - self.profile.min_x
        )
        normalized_y = (gaze_y - self.profile.min_y) / (
            self.profile.max_y - self.profile.min_y
        )
        normalized_x = min(1.0, max(0.0, normalized_x))
        normalized_y = min(1.0, max(0.0, normalized_y))
        return self._mapper.map(normalized_x, normalized_y)
