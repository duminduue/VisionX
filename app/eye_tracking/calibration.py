"""Collect gaze calibration samples and derive personalized coordinate ranges."""

from __future__ import annotations

from dataclasses import dataclass

from app.eye_tracking.gaze_estimator import GazeDirection


@dataclass(frozen=True)
class CalibrationPoint:
    """Known screen target and measured normalized gaze."""

    target_x: float
    target_y: float
    gaze_x: float
    gaze_y: float


@dataclass(frozen=True)
class CalibrationProfile:
    """Personalized gaze bounds learned from calibration samples."""

    min_x: float
    max_x: float
    min_y: float
    max_y: float


class GazeCalibration:
    """Collect target/gaze pairs and build a simple personalized profile."""

    def __init__(self) -> None:
        self._samples: list[CalibrationPoint] = []

    @property
    def samples(self) -> tuple[CalibrationPoint, ...]:
        return tuple(self._samples)

    def add_sample(self, target_x: float, target_y: float, gaze: GazeDirection) -> None:
        """Store a normalized screen target and its observed gaze direction."""
        for value in (target_x, target_y, gaze.horizontal, gaze.vertical):
            if not 0.0 <= float(value) <= 1.0:
                raise ValueError("calibration values must be normalized between 0 and 1.")
        self._samples.append(CalibrationPoint(
            float(target_x), float(target_y), float(gaze.horizontal), float(gaze.vertical)
        ))

    def clear(self) -> None:
        """Remove all collected calibration samples."""
        self._samples.clear()

    def build_profile(self) -> CalibrationProfile:
        """Return observed gaze bounds; require at least two calibration samples."""
        if len(self._samples) < 2:
            raise ValueError("at least two calibration samples are required.")
        xs = [sample.gaze_x for sample in self._samples]
        ys = [sample.gaze_y for sample in self._samples]
        if max(xs) == min(xs) or max(ys) == min(ys):
            raise ValueError("calibration samples must span both gaze axes.")
        return CalibrationProfile(min(xs), max(xs), min(ys), max(ys))
