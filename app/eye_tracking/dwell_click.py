"""Dwell-to-click trigger for gaze cursor interaction."""

from __future__ import annotations

from time import monotonic
from typing import Callable


class DwellClick:
    """Trigger a click after gaze remains in a small area for a set duration."""

    def __init__(
        self,
        dwell_seconds: float = 1.0,
        radius_pixels: float = 35.0,
        clock: Callable[[], float] = monotonic,
    ) -> None:
        if dwell_seconds <= 0:
            raise ValueError("dwell_seconds must be positive.")
        if radius_pixels <= 0:
            raise ValueError("radius_pixels must be positive.")
        self.dwell_seconds = float(dwell_seconds)
        self.radius_pixels = float(radius_pixels)
        self._clock = clock
        self._anchor: tuple[float, float] | None = None
        self._started: float | None = None
        self._triggered = False

    def update(self, x: float, y: float) -> bool:
        """Return True once when cursor dwells long enough at the same location."""
        now = self._clock()
        if self._anchor is None:
            self._anchor = (float(x), float(y))
            self._started = now
            self._triggered = False
            return False

        dx = float(x) - self._anchor[0]
        dy = float(y) - self._anchor[1]
        if dx * dx + dy * dy > self.radius_pixels * self.radius_pixels:
            self._anchor = (float(x), float(y))
            self._started = now
            self._triggered = False
            return False

        if not self._triggered and self._started is not None:
            if now - self._started >= self.dwell_seconds:
                self._triggered = True
                return True
        return False

    def reset(self) -> None:
        """Clear dwell tracking so a new dwell can begin."""
        self._anchor = None
        self._started = None
        self._triggered = False
