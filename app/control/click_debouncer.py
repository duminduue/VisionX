"""Prevent repeated click events from a continuously detected gesture."""

from __future__ import annotations

import time
from collections.abc import Callable


class ClickDebouncer:
    """Allow click events only after a configurable cooldown."""

    def __init__(
        self,
        cooldown_seconds: float = 0.35,
        clock: Callable[[], float] = time.monotonic,
    ) -> None:
        if cooldown_seconds < 0:
            raise ValueError("Cooldown must be non-negative.")
        self.cooldown_seconds = float(cooldown_seconds)
        self._clock = clock
        self._last_click: float | None = None

    def can_click(self) -> bool:
        """Return whether a click is currently permitted."""
        now = self._clock()
        if self._last_click is None or now - self._last_click >= self.cooldown_seconds:
            self._last_click = now
            return True
        return False

    def reset(self) -> None:
        """Reset cooldown state, allowing the next click immediately."""
        self._last_click = None
