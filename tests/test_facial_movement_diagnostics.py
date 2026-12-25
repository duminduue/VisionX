"""Tests for facial movement recognition diagnostics."""

import pytest
from app.core.facial_movement_diagnostics import FacialMovementDiagnostics


def test_matching_facial_movement_is_correct():
    assert FacialMovementDiagnostics().add_result("blink", "blink")["matched"]


def test_accuracy_reports_mixed_results():
    diagnostics = FacialMovementDiagnostics()
    diagnostics.add_result("blink", "blink")
    diagnostics.add_result("smile", "neutral")
    assert diagnostics.summary()["accuracy"] == pytest.approx(0.5)


def test_label_matching_ignores_case_and_whitespace():
    result = FacialMovementDiagnostics().add_result(" Smile ", "smile")
    assert result["matched"]


def test_confidence_mean_is_reported():
    diagnostics = FacialMovementDiagnostics()
    diagnostics.add_result("blink", "blink", 0.6)
    diagnostics.add_result("smile", "smile", 0.8)
    assert diagnostics.summary()["mean_confidence"] == pytest.approx(0.7)


def test_confidence_out_of_range_raises_error():
    with pytest.raises(ValueError):
        FacialMovementDiagnostics().add_result("blink", "blink", -0.1)


def test_empty_metrics_are_zero():
    summary = FacialMovementDiagnostics().summary()
    assert summary["accuracy"] == 0.0
    assert summary["total_samples"] == 0


def test_reset_clears_samples():
    diagnostics = FacialMovementDiagnostics()
    diagnostics.add_result("blink", "blink", 1.0)
    diagnostics.reset()
    assert diagnostics.summary()["total_samples"] == 0


def test_factory_creates_diagnostics_object():
    from app.core.facial_movement_diagnostics import create_facial_movement_diagnostics
    assert isinstance(create_facial_movement_diagnostics(), FacialMovementDiagnostics)
