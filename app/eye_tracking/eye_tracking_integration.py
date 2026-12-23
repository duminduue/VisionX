"""Small orchestration layer joining gaze extraction, calibration, mapping and cursor control."""

from dataclasses import dataclass
from typing import Optional

from app.eye_tracking.gaze_estimator import GazeEstimator
from app.eye_tracking.calibrated_mapper import CalibratedGazeMapper
from app.eye_tracking.gaze_cursor import GazeCursor


@dataclass(frozen=True)
class EyeTrackingResult:
    gaze_x: float
    gaze_y: float
    screen_x: int
    screen_y: int


class EyeTrackingPipeline:
    """Process eye-region and iris data through the gaze-control modules.

    Inputs are normalized iris centers and eye bounding boxes, represented as
    (x, y, width, height). This class intentionally does not own camera capture.
    """

    def __init__(self, mapper: CalibratedGazeMapper, cursor: GazeCursor):
        self._estimator = GazeEstimator()
        self._mapper = mapper
        self._cursor = cursor
        self._active = False
        self._paused = False

    @property
    def active(self) -> bool:
        return self._active

    @property
    def paused(self) -> bool:
        return self._paused

    def activate(self) -> None:
        self._active = True

    def deactivate(self) -> None:
        self._active = False
        self._cursor.deactivate()

    def pause(self) -> None:
        self._paused = True

    def resume(self) -> None:
        self._paused = False

    def process(self, iris_center, eye_box) -> Optional[EyeTrackingResult]:
        if not self._active or self._paused:
            return None
        gaze = self._estimator.estimate(iris_center, eye_box)
        screen = self._mapper.map(gaze.x, gaze.y)
        cursor_point = self._cursor.update(gaze.x, gaze.y)
        if cursor_point is not None:
            screen_x, screen_y = cursor_point
        else:
            screen_x, screen_y = screen.x, screen.y
        return EyeTrackingResult(gaze.x, gaze.y, int(screen_x), int(screen_y))
