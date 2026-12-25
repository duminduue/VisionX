"""Diagnostics for frames-per-second performance measurements."""

from __future__ import annotations


class FPSPerformanceDiagnostics:
    def __init__(self):
        self.samples_fps = []

    def record_fps(self, fps):
        value = float(fps)
        if value < 0:
            raise ValueError("FPS must be nonnegative")
        self.samples_fps.append(value)
        return {"fps": value}

    def summary(self):
        samples = self.samples_fps
        count = len(samples)
        return {
            "sample_count": count,
            "mean_fps": sum(samples) / count if count else 0.0,
            "min_fps": min(samples) if samples else 0.0,
            "max_fps": max(samples) if samples else 0.0,
            "below_target_count": sum(value < 30.0 for value in samples),
            "at_or_above_30fps_rate": (
                sum(value >= 30.0 for value in samples) / count if count else 0.0
            ),
        }

    def reset(self):
        self.samples_fps.clear()


def create_fps_performance_diagnostics():
    return FPSPerformanceDiagnostics()
