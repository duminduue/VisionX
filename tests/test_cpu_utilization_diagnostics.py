"""Tests for CPU utilization diagnostics."""

import pytest
from app.core.cpu_utilization_diagnostics import CPUUtilizationDiagnostics


def test_records_cpu_utilization_sample():
    assert CPUUtilizationDiagnostics().record_cpu_percent(42)["cpu_percent"] == 42


@pytest.mark.parametrize("value", [-1, 100.1])
def test_cpu_values_outside_percent_range_are_rejected(value):
    with pytest.raises(ValueError):
        CPUUtilizationDiagnostics().record_cpu_percent(value)


def test_mean_cpu_utilization_is_calculated():
    diagnostics = CPUUtilizationDiagnostics()
    diagnostics.record_cpu_percent(20)
    diagnostics.record_cpu_percent(40)
    assert diagnostics.summary()["mean_cpu_percent"] == 30


def test_minimum_and_maximum_cpu_utilization_are_reported():
    diagnostics = CPUUtilizationDiagnostics()
    for value in (10, 75, 50):
        diagnostics.record_cpu_percent(value)
    summary = diagnostics.summary()
    assert summary["min_cpu_percent"] == 10
    assert summary["max_cpu_percent"] == 75


def test_counts_samples_above_80_percent():
    diagnostics = CPUUtilizationDiagnostics()
    for value in (80, 81, 95, 60):
        diagnostics.record_cpu_percent(value)
    assert diagnostics.summary()["over_80_percent_count"] == 2


def test_empty_summary_returns_zero_metrics():
    summary = CPUUtilizationDiagnostics().summary()
    assert summary["sample_count"] == 0
    assert summary["mean_cpu_percent"] == 0.0


def test_reset_clears_cpu_samples():
    diagnostics = CPUUtilizationDiagnostics()
    diagnostics.record_cpu_percent(50)
    diagnostics.reset()
    assert diagnostics.summary()["sample_count"] == 0


def test_factory_returns_diagnostics_instance():
    from app.core.cpu_utilization_diagnostics import create_cpu_utilization_diagnostics
    assert isinstance(create_cpu_utilization_diagnostics(), CPUUtilizationDiagnostics)
