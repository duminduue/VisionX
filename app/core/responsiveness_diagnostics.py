"""Diagnostics and helper for measuring application responsiveness."""

from __future__ import annotations

import time


class ResponsivenessDiagnostics:
    def __init__(self):
        self.samples_ms = []

    def record_response_time(self, duration_ms):
        value = float(duration_ms)
        if value < 0:
            raise ValueError("response time must be nonnegative")
        self.samples_ms.append(value)
        return {"response_time_ms": value}

    def run_with_timer(self, callback, *args, **kwargs):
        start = time.perf_counter()
        result = callback(*args, **kwargs)
        elapsed_ms = (time.perf_counter() - start) * 1000.0
        self.record_response_time(elapsed_ms)
        return result, elapsed_ms

    def summary(self):
        values = self.samples_ms
        count = len(values)
        return {
            "sample_count": count,
            "mean_response_ms": sum(values) / count if count else 0.0,
            "min_response_ms": min(values) if values else 0.0,
            "max_response_ms": max(values) if values else 0.0,
            "under_100ms_count": sum(value <= 100.0 for value in values),
        }

    def reset(self):
        self.samples_ms.clear()


def create_responsiveness_diagnostics():
    return ResponsivenessDiagnostics()
