"""Lightweight FPS monitoring utilities for VisionX."""

from __future__ import annotations

import time


class FPSMonitor:
    """Track instantaneous and smoothed frames per second."""

    def __init__(self, smoothing: float = 0.9) -> None:
        if not 0.0 <= smoothing < 1.0:
            raise ValueError("smoothing must be in the range [0.0, 1.0)")
        self.smoothing = smoothing
        self._last_time = 0.0
        self.fps = 0.0

    def update(self) -> float:
        """Record a frame timestamp and return the smoothed FPS value."""
        now = time.perf_counter()
        if self._last_time > 0.0:
            delta = now - self._last_time
            if delta > 0.0:
                instant_fps = 1.0 / delta
                self.fps = (
                    instant_fps
                    if self.fps == 0.0
                    else self.smoothing * self.fps + (1.0 - self.smoothing) * instant_fps
                )
        self._last_time = now
        return self.fps

    def reset(self) -> None:
        """Reset timing state before starting a new capture session."""
        self._last_time = 0.0
        self.fps = 0.0
