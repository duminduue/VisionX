"""Diagnostics for CPU utilization measurements."""

from __future__ import annotations


class CPUUtilizationDiagnostics:
    def __init__(self):
        self.samples_percent = []

    def record_cpu_percent(self, percent):
        value = float(percent)
        if not 0.0 <= value <= 100.0:
            raise ValueError("CPU utilization must be between 0 and 100 percent")
        self.samples_percent.append(value)
        return {"cpu_percent": value}

    def summary(self):
        samples = self.samples_percent
        count = len(samples)
        return {
            "sample_count": count,
            "mean_cpu_percent": sum(samples) / count if count else 0.0,
            "min_cpu_percent": min(samples) if samples else 0.0,
            "max_cpu_percent": max(samples) if samples else 0.0,
            "over_80_percent_count": sum(value > 80.0 for value in samples),
        }

    def reset(self):
        self.samples_percent.clear()


def create_cpu_utilization_diagnostics():
    return CPUUtilizationDiagnostics()
