"""Diagnostics and lightweight helpers for image processing performance."""

from __future__ import annotations

import time


class ImageProcessingDiagnostics:
    def __init__(self):
        self.samples_ms = []
        self.frame_shapes = []

    def record_processing_time(self, duration_ms):
        value = float(duration_ms)
        if value < 0:
            raise ValueError("processing duration must be nonnegative")
        self.samples_ms.append(value)
        return {"processing_ms": value}

    def record_frame(self, frame):
        shape = getattr(frame, "shape", None)
        if shape is None or len(shape) < 2:
            raise ValueError("frame must expose a valid image shape")
        normalized_shape = tuple(int(dimension) for dimension in shape)
        self.frame_shapes.append(normalized_shape)
        return {"shape": normalized_shape, "valid": True}

    def process_with_timer(self, processor, frame):
        start = time.perf_counter()
        result = processor(frame)
        elapsed_ms = (time.perf_counter() - start) * 1000.0
        self.record_processing_time(elapsed_ms)
        return result, elapsed_ms

    def summary(self):
        samples = self.samples_ms
        count = len(samples)
        return {
            "sample_count": count,
            "mean_processing_ms": sum(samples) / count if count else 0.0,
            "min_processing_ms": min(samples) if samples else 0.0,
            "max_processing_ms": max(samples) if samples else 0.0,
            "frames_recorded": len(self.frame_shapes),
        }

    def reset(self):
        self.samples_ms.clear()
        self.frame_shapes.clear()


def create_image_processing_diagnostics():
    return ImageProcessingDiagnostics()
