"""Diagnostics and timing helper for model inference performance."""

from __future__ import annotations

import time


class ModelInferenceDiagnostics:
    def __init__(self):
        self.samples_ms = []
        self.batch_sizes = []

    def record_inference(self, duration_ms, batch_size=1):
        duration = float(duration_ms)
        size = int(batch_size)
        if duration < 0:
            raise ValueError("inference duration must be nonnegative")
        if size < 1:
            raise ValueError("batch size must be at least one")
        self.samples_ms.append(duration)
        self.batch_sizes.append(size)
        return {"inference_ms": duration, "batch_size": size}

    def infer_with_timer(self, model, inputs, batch_size=1):
        start = time.perf_counter()
        output = model(inputs)
        elapsed_ms = (time.perf_counter() - start) * 1000.0
        self.record_inference(elapsed_ms, batch_size=batch_size)
        return output, elapsed_ms

    def summary(self):
        count = len(self.samples_ms)
        return {
            "sample_count": count,
            "mean_inference_ms": sum(self.samples_ms) / count if count else 0.0,
            "min_inference_ms": min(self.samples_ms) if self.samples_ms else 0.0,
            "max_inference_ms": max(self.samples_ms) if self.samples_ms else 0.0,
            "total_items_inferred": sum(self.batch_sizes),
        }

    def reset(self):
        self.samples_ms.clear()
        self.batch_sizes.clear()


def create_model_inference_diagnostics():
    return ModelInferenceDiagnostics()
