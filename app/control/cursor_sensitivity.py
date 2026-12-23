"""User-configurable cursor movement sensitivity."""

from __future__ import annotations


class CursorSensitivity:
    """Scale cursor movement around the normalized center point."""

    def __init__(self, sensitivity: float = 1.0) -> None:
        self.set_sensitivity(sensitivity)

    def set_sensitivity(self, sensitivity: float) -> None:
        """Set movement scale; valid values range from 0.25 to 3.0."""
        if not 0.25 <= sensitivity <= 3.0:
            raise ValueError("Sensitivity must be between 0.25 and 3.0.")
        self.sensitivity = float(sensitivity)

    def apply(self, x: float, y: float) -> tuple[float, float]:
        """Scale normalized coordinates around center and clamp to [0, 1]."""
        scaled_x = 0.5 + (x - 0.5) * self.sensitivity
        scaled_y = 0.5 + (y - 0.5) * self.sensitivity
        return min(1.0, max(0.0, scaled_x)), min(1.0, max(0.0, scaled_y))
