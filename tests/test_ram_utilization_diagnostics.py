"""Tests for RAM utilization diagnostics."""

import pytest
from app.core.ram_utilization_diagnostics import RAMUtilizationDiagnostics


def test_records_used_ram_sample():
    result = RAMUtilizationDiagnostics().record_ram_usage(512)
    assert result["used_mb"] == 512
    assert result["percent"] is None


def test_calculates_usage_percent_when_total_is_provided():
    result = RAMUtilizationDiagnostics().record_ram_usage(500, 2000)
    assert result["percent"] == 25


def test_negative_used_ram_is_rejected():
    with pytest.raises(ValueError):
        RAMUtilizationDiagnostics().record_ram_usage(-1)


def test_invalid_total_or_used_above_total_is_rejected():
    diagnostics = RAMUtilizationDiagnostics()
    with pytest.raises(ValueError):
        diagnostics.record_ram_usage(10, 0)
    with pytest.raises(ValueError):
        diagnostics.record_ram_usage(101, 100)


def test_summary_reports_mean_min_and_max_usage():
    diagnostics = RAMUtilizationDiagnostics()
    diagnostics.record_ram_usage(100)
    diagnostics.record_ram_usage(300)
    summary = diagnostics.summary()
    assert summary["mean_used_mb"] == 200
    assert summary["min_used_mb"] == 100
    assert summary["max_used_mb"] == 300


def test_mean_percent_uses_samples_with_total_memory():
    diagnostics = RAMUtilizationDiagnostics()
    diagnostics.record_ram_usage(500, 1000)
    diagnostics.record_ram_usage(500, 2000)
    assert diagnostics.summary()["mean_percent"] == pytest.approx(37.5)


def test_empty_summary_returns_zero_usage():
    summary = RAMUtilizationDiagnostics().summary()
    assert summary["sample_count"] == 0
    assert summary["mean_used_mb"] == 0.0


def test_reset_clears_ram_samples():
    diagnostics = RAMUtilizationDiagnostics()
    diagnostics.record_ram_usage(100)
    diagnostics.reset()
    assert diagnostics.summary()["sample_count"] == 0


def test_factory_returns_diagnostics_instance():
    from app.core.ram_utilization_diagnostics import create_ram_utilization_diagnostics
    assert isinstance(create_ram_utilization_diagnostics(), RAMUtilizationDiagnostics)
