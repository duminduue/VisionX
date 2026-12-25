"""Lightweight, dependency-free performance profiling helpers for VisionX."""

from __future__ import annotations

from collections import defaultdict
from time import perf_counter


class PerformanceProfiler:
    """Collect elapsed-time samples by operation name."""

    def __init__(self, max_samples=500):
        max_samples = int(max_samples)
        if max_samples < 1:
            raise ValueError("max_samples must be at least 1")
        self.max_samples = max_samples
        self._samples = defaultdict(list)

    def record(self, operation, elapsed_seconds):
        name = str(operation).strip()
        elapsed = float(elapsed_seconds)
        if not name:
            raise ValueError("operation name cannot be empty")
        if elapsed < 0:
            raise ValueError("elapsed time cannot be negative")
        samples = self._samples[name]
        samples.append(elapsed)
        if len(samples) > self.max_samples:
            del samples[:-self.max_samples]
        return elapsed

    def measure(self, operation):
        """Context manager that records duration even if the operation raises."""
        return _Measurement(self, operation)

    def summary(self, operation):
        samples = self._samples.get(str(operation).strip(), [])
        if not samples:
            return None
        ordered = sorted(samples)
        count = len(ordered)
        return {
            "count": count,
            "mean_seconds": sum(ordered) / count,
            "min_seconds": ordered[0],
            "max_seconds": ordered[-1],
            "p95_seconds": ordered[min(count - 1, int(0.95 * (count - 1)))],
        }

    def operations(self):
        return sorted(self._samples)

    def clear(self, operation=None):
        if operation is None:
            self._samples.clear()
        else:
            self._samples.pop(str(operation).strip(), None)


class _Measurement:
    def __init__(self, profiler, operation):
        self.profiler = profiler
        self.operation = operation
        self.started = None

    def __enter__(self):
        self.started = perf_counter()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.profiler.record(self.operation, perf_counter() - self.started)
        return False


def create_performance_profiler(**kwargs):
    return PerformanceProfiler(**kwargs)
