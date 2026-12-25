"""Tests for error handling diagnostics."""

import pytest
from app.core.error_handling_diagnostics import ErrorHandlingDiagnostics


def test_records_error_and_recovery_status():
    record = ErrorHandlingDiagnostics().record_error("camera", "frame read failed", True, "retry")
    assert record["recovered"]
    assert record["recovery_action"] == "retry"


def test_error_category_and_message_are_required():
    diagnostics = ErrorHandlingDiagnostics()
    with pytest.raises(ValueError):
        diagnostics.record_error("", "failed")
    with pytest.raises(ValueError):
        diagnostics.record_error("camera", " ")


def test_summary_counts_recovered_and_unrecovered_errors():
    diagnostics = ErrorHandlingDiagnostics()
    diagnostics.record_error("camera", "read error", True)
    diagnostics.record_error("voice", "mic unavailable", False)
    summary = diagnostics.summary()
    assert summary["recovered_errors"] == 1
    assert summary["unrecovered_errors"] == 1


def test_recovery_rate_is_calculated():
    diagnostics = ErrorHandlingDiagnostics()
    diagnostics.record_error("camera", "error one", True)
    diagnostics.record_error("voice", "error two", True)
    diagnostics.record_error("ui", "error three", False)
    assert diagnostics.summary()["recovery_rate"] == pytest.approx(2 / 3)


def test_summary_lists_unique_sorted_categories():
    diagnostics = ErrorHandlingDiagnostics()
    diagnostics.record_error("voice", "a")
    diagnostics.record_error("camera", "b")
    diagnostics.record_error("voice", "c")
    assert diagnostics.summary()["categories"] == ["camera", "voice"]


def test_empty_summary_has_zero_recovery_rate():
    assert ErrorHandlingDiagnostics().summary()["recovery_rate"] == 0.0


def test_reset_clears_error_records():
    diagnostics = ErrorHandlingDiagnostics()
    diagnostics.record_error("camera", "failed")
    diagnostics.reset()
    assert diagnostics.summary()["total_errors"] == 0


def test_factory_returns_diagnostics_instance():
    from app.core.error_handling_diagnostics import create_error_handling_diagnostics
    assert isinstance(create_error_handling_diagnostics(), ErrorHandlingDiagnostics)
