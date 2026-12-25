"""Diagnostics for eye tracking accuracy and gaze calibration."""

from __future__ import annotations


class EyeTrackingDiagnostics:
    def __init__(self, tolerance_pixels=30):
        self.tolerance_pixels = float(tolerance_pixels)
        if self.tolerance_pixels < 0:
            raise ValueError("tolerance must be nonnegative")
        self.samples = []
        self.calibration_points = 0
        self.calibration_valid = 0

    def record_gaze(self, expected, predicted):
        ex, ey = expected
        px, py = predicted
        error = ((float(px) - float(ex)) ** 2 + (float(py) - float(ey)) ** 2) ** 0.5
        self.samples.append(error)
        return {"error_pixels": error, "within_tolerance": error <= self.tolerance_pixels}

    def record_calibration(self, valid):
        self.calibration_points += 1
        if bool(valid):
            self.calibration_valid += 1

    def summary(self):
        count = len(self.samples)
        return {
            "gaze_samples": count,
            "mean_error_pixels": sum(self.samples) / count if count else 0.0,
            "max_error_pixels": max(self.samples) if self.samples else 0.0,
            "accuracy_rate": sum(error <= self.tolerance_pixels for error in self.samples) / count if count else 0.0,
            "calibration_points": self.calibration_points,
            "calibration_success_rate": self.calibration_valid / self.calibration_points if self.calibration_points else 0.0,
        }

    def reset(self):
        self.samples.clear()
        self.calibration_points = self.calibration_valid = 0


def create_eye_tracking_diagnostics(**kwargs):
    return EyeTrackingDiagnostics(**kwargs)
