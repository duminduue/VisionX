"""Tests for gaze calibration diagnostics."""

import pytest
from app.core.gaze_calibration_diagnostics import GazeCalibrationDiagnostics


def test_calibration_point_with_small_error_is_accepted():
    result = GazeCalibrationDiagnostics().add_point((0, 0), (3, 4))
    assert result["accepted"]
    assert result["error_pixels"] == pytest.approx(5)


def test_point_with_large_error_is_rejected():
    result = GazeCalibrationDiagnostics(max_error_pixels=5).add_point((0, 0), (10, 0))
    assert not result["accepted"]


def test_invalid_calibration_point_is_rejected_even_with_small_error():
    result = GazeCalibrationDiagnostics().add_point((0, 0), (0, 0), valid=False)
    assert not result["accepted"]


def test_calibration_ready_when_required_valid_points_collected():
    diagnostics = GazeCalibrationDiagnostics(required_points=3)
    for point in range(3):
        diagnostics.add_point((point, point), (point, point))
    assert diagnostics.summary()["ready"]


def test_calibration_not_ready_with_too_few_accepted_points():
    diagnostics = GazeCalibrationDiagnostics(required_points=3)
    diagnostics.add_point((0, 0), (0, 0))
    diagnostics.add_point((1, 1), (1, 1))
    assert not diagnostics.summary()["ready"]


def test_summary_reports_mean_and_max_error():
    diagnostics = GazeCalibrationDiagnostics()
    diagnostics.add_point((0, 0), (3, 4))
    diagnostics.add_point((0, 0), (0, 12))
    assert diagnostics.summary()["mean_error_pixels"] == pytest.approx(8.5)
    assert diagnostics.summary()["max_error_pixels"] == 12


def test_reset_clears_calibration_points():
    diagnostics = GazeCalibrationDiagnostics()
    diagnostics.add_point((0, 0), (0, 0))
    diagnostics.reset()
    assert diagnostics.summary()["collected_points"] == 0


def test_rejects_invalid_required_point_count():
    with pytest.raises(ValueError):
        GazeCalibrationDiagnostics(required_points=0)
