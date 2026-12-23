"""Orchestrate eye-region gaze estimation and smoothed cursor mapping."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

from app.eye_tracking.gaze_estimator import GazeEstimator
from app.eye_tracking.iris_detector import IrisPosition
from app.eye_tracking.eye_region_detector import EyeRegion
from app.eye_tracking.gaze_cursor import GazeCursor


@dataclass(frozen=True)
class EyeTrackingResult:
    gaze_x: float
    gaze_y: float
    screen_x: int
    screen_y: int


class EyeTrackingPipeline:
    """Process detected iris and eye-region data; camera capture stays external."""

    def __init__(self, cursor: GazeCursor, estimator: GazeEstimator | None = None):
        self._estimator = estimator or GazeEstimator()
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
        self._cursor.activate()

    def deactivate(self) -> None:
        self._active = False
        self._cursor.deactivate()

    def pause(self) -> None:
        self._paused = True

    def resume(self) -> None:
        self._paused = False

    def process(self, iris: IrisPosition, eye: EyeRegion) -> Optional[EyeTrackingResult]:
        if not self._active or self._paused:
            return None
        gaze = self._estimator.estimate(iris, eye)
        point = self._cursor.update(gaze.horizontal, gaze.vertical)
        if point is None:
            return None
        return EyeTrackingResult(gaze.horizontal, gaze.vertical, point.x, point.y)
