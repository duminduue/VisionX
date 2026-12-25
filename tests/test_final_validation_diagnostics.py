"""Tests for VisionX final validation diagnostics."""

import pytest
from app.core.final_validation_diagnostics import FinalValidationDiagnostics


def test_records_named_validation_check():
    diagnostics = FinalValidationDiagnostics()
    assert diagnostics.record_check("webcam", True)["passed"] is True


def test_rejects_empty_check_name():
    with pytest.raises(ValueError):
        FinalValidationDiagnostics().record_check(" ", True)


def test_missing_checks_lists_required_checks():
    diagnostics = FinalValidationDiagnostics()
    assert "webcam" in diagnostics.missing_checks()


def test_failed_checks_lists_failed_results():
    diagnostics = FinalValidationDiagnostics()
    diagnostics.record_check("webcam", False)
    assert diagnostics.failed_checks() == ["webcam"]


def test_summary_counts_recorded_checks():
    diagnostics = FinalValidationDiagnostics()
    diagnostics.record_check("unit_tests", True)
    diagnostics.record_check("webcam", False)
    summary = diagnostics.summary()
    assert summary["total_checks"] == 2
    assert summary["passed_checks"] == 1
    assert summary["failed_checks"] == 1


def test_summary_reports_incomplete_validation():
    summary = FinalValidationDiagnostics().summary()
    assert summary["validation_complete"] is False
    assert summary["missing_checks"]


def test_completion_rate_uses_required_check_list():
    diagnostics = FinalValidationDiagnostics()
    diagnostics.record_check("unit_tests", True)
    assert diagnostics.summary()["completion_rate"] == pytest.approx(
        1 / len(diagnostics.REQUIRED_CHECKS)
    )


def test_complete_validation_requires_all_checks_passed():
    diagnostics = FinalValidationDiagnostics()
    for name in diagnostics.REQUIRED_CHECKS:
        diagnostics.record_check(name, True)
    assert diagnostics.summary()["validation_complete"] is True


def test_failed_required_check_prevents_validation_complete():
    diagnostics = FinalValidationDiagnostics()
    for name in diagnostics.REQUIRED_CHECKS:
        diagnostics.record_check(name, name != "webcam")
    summary = diagnostics.summary()
    assert summary["validation_complete"] is False
    assert "webcam" in summary["failed_check_names"]


def test_reset_clears_validation_results():
    diagnostics = FinalValidationDiagnostics()
    diagnostics.record_check("unit_tests", True)
    diagnostics.reset()
    assert diagnostics.summary()["total_checks"] == 0
