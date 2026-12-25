"""Tests for FPS performance diagnostics."""

import pytest
from app.core.fps_performance_diagnostics import FPSPerformanceDiagnostics


def test_records_fps_sample():
    assert FPSPerformanceDiagnostics().record_fps(60)["fps"] == 60


def test_negative_fps_is_rejected():
    with pytest.raises(ValueError):
        FPSPerformanceDiagnostics().record_fps(-1)


def test_summary_calculates_mean_fps():
    diagnostics = FPSPerformanceDiagnostics()
    diagnostics.record_fps(30)
    diagnostics.record_fps(60)
    assert diagnostics.summary()["mean_fps"] == 45


def test_summary_reports_minimum_and_maximum_fps():
    diagnostics = FPSPerformanceDiagnostics()
    for value in (24, 60, 45):
        diagnostics.record_fps(value)
    summary = diagnostics.summary()
    assert summary["min_fps"] == 24
    assert summary["max_fps"] == 60


def test_counts_samples_below_30_fps_target():
    diagnostics = FPSPerformanceDiagnostics()
    for value in (20, 29, 30, 60):
        diagnostics.record_fps(value)
    assert diagnostics.summary()["below_target_count"] == 2


def test_calculates_rate_at_or_above_30_fps():
    diagnostics = FPSPerformanceDiagnostics()
    for value in (20, 30, 60, 15):
        diagnostics.record_fps(value)
    assert diagnostics.summary()["at_or_above_30fps_rate"] == pytest.approx(0.5)


def test_empty_summary_returns_zero_metrics():
    summary = FPSPerformanceDiagnostics().summary()
    assert summary["mean_fps"] == 0.0
    assert summary["sample_count"] == 0


def test_reset_clears_fps_samples():
    diagnostics = FPSPerformanceDiagnostics()
    diagnostics.record_fps(60)
    diagnostics.reset()
    assert diagnostics.summary()["sample_count"] == 0
