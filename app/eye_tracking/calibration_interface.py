"""Framework-independent calibration session state for the gaze UI."""

from __future__ import annotations

from app.eye_tracking.calibration import GazeCalibration, CalibrationProfile
from app.eye_tracking.gaze_estimator import GazeDirection


class CalibrationInterface:
    """Manage a sequence of normalized screen targets during calibration."""

    TARGETS: tuple[tuple[float, float], ...] = (
        (0.1, 0.1), (0.5, 0.1), (0.9, 0.1),
        (0.1, 0.5), (0.5, 0.5), (0.9, 0.5),
        (0.1, 0.9), (0.5, 0.9), (0.9, 0.9),
    )

    def __init__(self, calibration: GazeCalibration | None = None) -> None:
        self.calibration = calibration or GazeCalibration()
        self._index = 0

    @property
    def current_target(self) -> tuple[float, float] | None:
        if self._index >= len(self.TARGETS):
            return None
        return self.TARGETS[self._index]

    @property
    def progress(self) -> tuple[int, int]:
        return self._index, len(self.TARGETS)

    @property
    def is_complete(self) -> bool:
        return self._index >= len(self.TARGETS)

    def record_current(self, gaze: GazeDirection) -> tuple[float, float]:
        """Record gaze for current target and advance; return target recorded."""
        target = self.current_target
        if target is None:
            raise RuntimeError("calibration session is already complete.")
        self.calibration.add_sample(target[0], target[1], gaze)
        self._index += 1
        return target

    def finish(self) -> CalibrationProfile:
        """Build personalized profile after collecting session samples."""
        if not self.is_complete:
            raise RuntimeError("complete all calibration targets before finishing.")
        return self.calibration.build_profile()

    def restart(self) -> None:
        """Reset target sequence and collected samples."""
        self.calibration.clear()
        self._index = 0
