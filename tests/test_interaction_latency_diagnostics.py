"""Tests for interaction latency diagnostics."""

import pytest
from app.core.interaction_latency_diagnostics import InteractionLatencyDiagnostics


def test_records_latency_sample():
    result = InteractionLatencyDiagnostics().record_latency(12.5)
    assert result["latency_ms"] == 12.5


def test_negative_latency_is_rejected():
    with pytest.raises(ValueError):
        InteractionLatencyDiagnostics().record_latency(-1)


def test_summary_calculates_mean_latency():
    diagnostics = InteractionLatencyDiagnostics()
    diagnostics.record_latency(10)
    diagnostics.record_latency(20)
    assert diagnostics.summary()["mean_latency_ms"] == 15


def test_summary_reports_min_and_max_latency():
    diagnostics = InteractionLatencyDiagnostics()
    for value in (8, 22, 14):
        diagnostics.record_latency(value)
    summary = diagnostics.summary()
    assert summary["min_latency_ms"] == 8
    assert summary["max_latency_ms"] == 22


def test_p95_latency_is_reported_from_samples():
    diagnostics = InteractionLatencyDiagnostics()
    for value in range(1, 101):
        diagnostics.record_latency(value)
    assert diagnostics.summary()["p95_latency_ms"] == 95


def test_empty_summary_returns_zero_metrics():
    summary = InteractionLatencyDiagnostics().summary()
    assert summary["sample_count"] == 0
    assert summary["mean_latency_ms"] == 0.0


def test_reset_clears_latency_samples():
    diagnostics = InteractionLatencyDiagnostics()
    diagnostics.record_latency(10)
    diagnostics.reset()
    assert diagnostics.summary()["sample_count"] == 0


def test_factory_returns_diagnostics_instance():
    from app.core.interaction_latency_diagnostics import create_interaction_latency_diagnostics
    assert isinstance(create_interaction_latency_diagnostics(), InteractionLatencyDiagnostics)
