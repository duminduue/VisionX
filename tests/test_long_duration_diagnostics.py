"""Tests for long-duration operation diagnostics."""

import pytest
from app.core.long_duration_diagnostics import LongDurationDiagnostics


def test_start_initializes_session():
    diagnostics = LongDurationDiagnostics()
    assert diagnostics.start(timestamp=10) == 10
    assert diagnostics.summary(timestamp=11)["started"]


def test_record_successful_cycle():
    diagnostics = LongDurationDiagnostics()
    diagnostics.record_cycle()
    assert diagnostics.summary()["cycles_completed"] == 1


def test_record_failed_cycle_and_error():
    diagnostics = LongDurationDiagnostics()
    diagnostics.record_cycle(success=False, error="camera timeout")
    summary = diagnostics.summary()
    assert summary["cycles_failed"] == 1
    assert summary["errors"] == ["camera timeout"]


def test_finish_reports_duration():
    diagnostics = LongDurationDiagnostics()
    diagnostics.start(timestamp=2)
    summary = diagnostics.finish(timestamp=7)
    assert summary["duration_seconds"] == 5


def test_finish_requires_started_session():
    with pytest.raises(RuntimeError):
        LongDurationDiagnostics().finish(timestamp=1)


def test_finish_rejects_earlier_timestamp():
    diagnostics = LongDurationDiagnostics()
    diagnostics.start(timestamp=5)
    with pytest.raises(ValueError):
        diagnostics.finish(timestamp=4)


def test_summary_calculates_success_rate():
    diagnostics = LongDurationDiagnostics()
    diagnostics.record_cycle(success=True)
    diagnostics.record_cycle(success=True)
    diagnostics.record_cycle(success=False)
    assert diagnostics.summary()["success_rate"] == pytest.approx(2 / 3)


def test_summary_empty_session_has_zero_rate():
    assert LongDurationDiagnostics().summary()["success_rate"] == 0.0


def test_reset_clears_session_and_metrics():
    diagnostics = LongDurationDiagnostics()
    diagnostics.start(timestamp=1)
    diagnostics.record_cycle()
    diagnostics.finish(timestamp=2)
    diagnostics.reset()
    summary = diagnostics.summary()
    assert summary["started"] is False
    assert summary["total_cycles"] == 0
    assert summary["errors"] == []
