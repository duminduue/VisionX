"""Diagnostics for RAM utilization measurements."""

from __future__ import annotations


class RAMUtilizationDiagnostics:
    def __init__(self):
        self.samples_mb = []

    def record_ram_usage(self, used_mb, total_mb=None):
        used = float(used_mb)
        total = float(total_mb) if total_mb is not None else None
        if used < 0:
            raise ValueError("RAM usage must be nonnegative")
        if total is not None and (total <= 0 or used > total):
            raise ValueError("total RAM must be positive and used RAM cannot exceed total")
        percent = used / total * 100.0 if total is not None else None
        sample = {"used_mb": used, "total_mb": total, "percent": percent}
        self.samples_mb.append(sample)
        return sample.copy()

    def summary(self):
        count = len(self.samples_mb)
        used_values = [sample["used_mb"] for sample in self.samples_mb]
        percent_values = [sample["percent"] for sample in self.samples_mb if sample["percent"] is not None]
        return {
            "sample_count": count,
            "mean_used_mb": sum(used_values) / count if count else 0.0,
            "min_used_mb": min(used_values) if used_values else 0.0,
            "max_used_mb": max(used_values) if used_values else 0.0,
            "mean_percent": sum(percent_values) / len(percent_values) if percent_values else None,
        }

    def reset(self):
        self.samples_mb.clear()


def create_ram_utilization_diagnostics():
    return RAMUtilizationDiagnostics()
