"""Diagnostics for measuring interaction pipeline latency."""

from __future__ import annotations


class InteractionLatencyDiagnostics:
    def __init__(self):
        self.samples_ms = []

    def record_latency(self, latency_ms):
        value = float(latency_ms)
        if value < 0:
            raise ValueError("latency must be nonnegative")
        self.samples_ms.append(value)
        return {"latency_ms": value}

    def summary(self):
        samples = self.samples_ms
        count = len(samples)
        ordered = sorted(samples)
        p95_index = max(0, int(0.95 * count + 0.999999) - 1) if count else 0
        return {
            "sample_count": count,
            "mean_latency_ms": sum(samples) / count if count else 0.0,
            "min_latency_ms": min(samples) if samples else 0.0,
            "max_latency_ms": max(samples) if samples else 0.0,
            "p95_latency_ms": ordered[p95_index] if samples else 0.0,
        }

    def reset(self):
        self.samples_ms.clear()


def create_interaction_latency_diagnostics():
    return InteractionLatencyDiagnostics()
