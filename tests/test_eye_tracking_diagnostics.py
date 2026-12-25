"""Tests for eye tracking and gaze calibration diagnostics."""

import pytest
from app.core.eye_tracking_diagnostics import EyeTrackingDiagnostics


def test_exact_gaze_prediction_has_zero_error():
    result = EyeTrackingDiagnostics().record_gaze((100, 200), (100, 200))
    assert result["error_pixels"] == 0
    assert result["within_tolerance"]


def test_gaze_error_is_euclidean_pixel_distance():
    result = EyeTrackingDiagnostics().record_gaze((0, 0), (3, 4))
    assert result["error_pixels"] == pytest.approx(5.0)


def test_accuracy_rate_uses_pixel_tolerance():
    diagnostics = EyeTrackingDiagnostics(tolerance_pixels=5)
    diagnostics.record_gaze((0, 0), (3, 4))
    diagnostics.record_gaze((0, 0), (10, 0))
    assert diagnostics.summary()["accuracy_rate"] == pytest.approx(0.5)


def test_mean_and_max_gaze_error_are_reported():
    diagnostics = EyeTrackingDiagnostics()
    diagnostics.record_gaze((0, 0), (3, 4))
    diagnostics.record_gaze((0, 0), (0, 12))
    assert diagnostics.summary()["mean_error_pixels"] == pytest.approx(8.5)
    assert diagnostics.summary()["max_error_pixels"] == 12


def test_calibration_success_rate_is_aggregated():
    diagnostics = EyeTrackingDiagnostics()
    diagnostics.record_calibration(True)
    diagnostics.record_calibration(False)
    assert diagnostics.summary()["calibration_success_rate"] == pytest.approx(0.5)


def test_empty_metrics_are_safe():
    summary = EyeTrackingDiagnostics().summary()
    assert summary["gaze_samples"] == 0
    assert summary["accuracy_rate"] == 0.0


def test_reset_clears_gaze_and_calibration_metrics():
    diagnostics = EyeTrackingDiagnostics()
    diagnostics.record_gaze((0, 0), (1, 1))
    diagnostics.record_calibration(True)
    diagnostics.reset()
    assert diagnostics.summary()["gaze_samples"] == 0
    assert diagnostics.summary()["calibration_points"] == 0


def test_rejects_negative_tolerance():
    with pytest.raises(ValueError):
        EyeTrackingDiagnostics(tolerance_pixels=-1)
