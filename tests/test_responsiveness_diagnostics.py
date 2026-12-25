"""Tests for application responsiveness diagnostics."""

import pytest
from app.core.responsiveness_diagnostics import ResponsivenessDiagnostics


def test_records_response_time():
    assert ResponsivenessDiagnostics().record_response_time(25)["response_time_ms"] == 25


def test_negative_response_time_is_rejected():
    with pytest.raises(ValueError):
        ResponsivenessDiagnostics().record_response_time(-1)


def test_timer_runs_callback_and_returns_value():
    diagnostics = ResponsivenessDiagnostics()
    result, elapsed = diagnostics.run_with_timer(lambda value: value + 5, 7)
    assert result == 12
    assert elapsed >= 0
    assert diagnostics.summary()["sample_count"] == 1


def test_timer_supports_callback_keyword_arguments():
    diagnostics = ResponsivenessDiagnostics()
    result, elapsed = diagnostics.run_with_timer(lambda *, value: value * 2, value=4)
    assert result == 8
    assert elapsed >= 0


def test_summary_calculates_mean_response_time():
    diagnostics = ResponsivenessDiagnostics()
    diagnostics.record_response_time(20)
    diagnostics.record_response_time(40)
    assert diagnostics.summary()["mean_response_ms"] == 30


def test_summary_reports_min_and_max_response_time():
    diagnostics = ResponsivenessDiagnostics()
    for value in (10, 35, 20):
        diagnostics.record_response_time(value)
    summary = diagnostics.summary()
    assert summary["min_response_ms"] == 10
    assert summary["max_response_ms"] == 35


def test_counts_responses_under_100ms():
    diagnostics = ResponsivenessDiagnostics()
    for value in (50, 100, 101):
        diagnostics.record_response_time(value)
    assert diagnostics.summary()["under_100ms_count"] == 2


def test_empty_summary_returns_zero_metrics():
    summary = ResponsivenessDiagnostics().summary()
    assert summary["sample_count"] == 0
    assert summary["mean_response_ms"] == 0.0


def test_reset_clears_response_time_samples():
    diagnostics = ResponsivenessDiagnostics()
    diagnostics.record_response_time(10)
    diagnostics.reset()
    assert diagnostics.summary()["sample_count"] == 0
