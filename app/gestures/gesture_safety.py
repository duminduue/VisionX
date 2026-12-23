"""Safety gate for gesture-driven desktop actions."""

from __future__ import annotations


class GestureSafety:
    """Require enabled mode, active tracking, and a confident gesture."""

    def __init__(self, min_confidence: float = 0.75) -> None:
        if not 0.0 <= min_confidence <= 1.0:
            raise ValueError("Minimum confidence must be between 0 and 1.")
        self.min_confidence = float(min_confidence)

    def allow_action(
        self,
        *,
        gesture_mode_active: bool,
        tracking_active: bool,
        confidence: float,
        gesture: str | None = None,
    ) -> bool:
        """Return True only when all safety conditions are satisfied."""
        if not 0.0 <= confidence <= 1.0:
            return False
        if not gesture_mode_active or not tracking_active:
            return False
        if confidence < self.min_confidence:
            return False
        if gesture is None or gesture == "unknown":
            return False
        return True
