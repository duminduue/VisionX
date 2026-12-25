"""Adaptive gesture sensitivity based on recent recognition quality."""

from __future__ import annotations

from collections import deque
import math


class AdaptiveSensitivity:
    def __init__(self, initial=1.0, minimum=0.5, maximum=2.0, window_size=5):
        values = (float(initial), float(minimum), float(maximum))
        if not all(math.isfinite(v) for v in values):
            raise ValueError("sensitivity values must be finite")
        self.minimum, self.maximum = values[1], values[2]
        if self.minimum <= 0 or self.maximum < self.minimum:
            raise ValueError("invalid sensitivity bounds")
        if not self.minimum <= values[0] <= self.maximum:
            raise ValueError("initial sensitivity must be within bounds")
        if int(window_size) < 1:
            raise ValueError("window_size must be positive")
        self.value = values[0]
        self._scores = deque(maxlen=int(window_size))

    def update(self, confidence):
        score = float(confidence)
        if not math.isfinite(score) or not 0.0 <= score <= 1.0:
            raise ValueError("confidence must be between 0 and 1")
        self._scores.append(score)
        average = sum(self._scores) / len(self._scores)
        if average < 0.55:
            self.value = min(self.maximum, self.value + 0.1)
        elif average > 0.85:
            self.value = max(self.minimum, self.value - 0.1)
        return self.value

    @property
    def recent_average(self):
        return sum(self._scores) / len(self._scores) if self._scores else None

    def reset(self, value=1.0):
        value = float(value)
        if not math.isfinite(value) or not self.minimum <= value <= self.maximum:
            raise ValueError("reset value must be within bounds")
        self.value = value
        self._scores.clear()
        return self.value


def create_adaptive_sensitivity(**kwargs):
    return AdaptiveSensitivity(**kwargs)
