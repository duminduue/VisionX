"""Tests for application stability diagnostics."""

import pytest
from app.core.application_stability_diagnostics import ApplicationStabilityDiagnostics


def test_records_completed_cycle():
    result = ApplicationStabilityDiagnostics().record_cycle(True, duration_seconds=1.5)
    assert result["completed"]
    assert result["duration_seconds"] == 1.5


def test_exception_marks_cycle_failed():
    result = ApplicationStabilityDiagnostics().record_cycle(True, exception="runtime error")
    assert not result["completed"]
    assert result["exception"] == "runtime error"


def test_summary_counts_completed_and_failed_cycles():
    diagnostics = ApplicationStabilityDiagnostics()
    diagnostics.record_cycle(True)
    diagnostics.record_cycle(False)
    assert diagnostics.summary()["completed_cycles"] == 1
    assert diagnostics.summary()["failed_cycles"] == 1


def test_completion_rate_is_calculated():
    diagnostics = ApplicationStabilityDiagnostics()
    diagnostics.record_cycle(True)
    diagnostics.record_cycle(True)
    diagnostics.record_cycle(False)
    assert diagnostics.summary()["completion_rate"] == pytest.approx(2 / 3)


def test_runtime_duration_metrics_are_reported():
    diagnostics = ApplicationStabilityDiagnostics()
    diagnostics.record_cycle(True, duration_seconds=2)
    diagnostics.record_cycle(True, duration_seconds=4)
    summary = diagnostics.summary()
    assert summary["total_runtime_seconds"] == 6
    assert summary["mean_cycle_seconds"] == 3


def test_negative_duration_is_rejected():
    with pytest.raises(ValueError):
        ApplicationStabilityDiagnostics().record_cycle(duration_seconds=-1)


def test_empty_summary_has_zero_metrics():
    summary = ApplicationStabilityDiagnostics().summary()
    assert summary["completion_rate"] == 0.0
    assert summary["total_cycles"] == 0


def test_reset_clears_cycle_history():
    diagnostics = ApplicationStabilityDiagnostics()
    diagnostics.record_cycle(True)
    diagnostics.reset()
    assert diagnostics.summary()["total_cycles"] == 0
