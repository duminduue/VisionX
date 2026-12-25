"""Diagnostics for gaze calibration point coverage and mapping quality."""

from __future__ import annotations


class GazeCalibrationDiagnostics:
    def __init__(self, required_points=5, max_error_pixels=50):
        self.required_points = int(required_points)
        self.max_error_pixels = float(max_error_pixels)
        if self.required_points < 1 or self.max_error_pixels < 0:
            raise ValueError("required points must be positive and error threshold nonnegative")
        self.points = []

    def add_point(self, expected, measured, valid=True):
        ex, ey = expected
        mx, my = measured
        error = ((float(mx) - float(ex)) ** 2 + (float(my) - float(ey)) ** 2) ** 0.5
        self.points.append({"error": error, "valid": bool(valid)})
        return {"error_pixels": error, "accepted": bool(valid) and error <= self.max_error_pixels}

    def summary(self):
        accepted = sum(point["valid"] and point["error"] <= self.max_error_pixels for point in self.points)
        errors = [point["error"] for point in self.points]
        return {
            "collected_points": len(self.points),
            "accepted_points": accepted,
            "ready": accepted >= self.required_points,
            "mean_error_pixels": sum(errors) / len(errors) if errors else 0.0,
            "max_error_pixels": max(errors) if errors else 0.0,
        }

    def reset(self):
        self.points.clear()


def create_gaze_calibration_diagnostics(**kwargs):
    return GazeCalibrationDiagnostics(**kwargs)
