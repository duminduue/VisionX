"""Diagnostics for virtual mouse screen mapping and cursor precision."""

from __future__ import annotations


class VirtualMouseDiagnostics:
    def __init__(self, screen_width, screen_height, tolerance_pixels=10):
        self.screen_width = int(screen_width)
        self.screen_height = int(screen_height)
        self.tolerance_pixels = float(tolerance_pixels)
        if self.screen_width <= 0 or self.screen_height <= 0 or self.tolerance_pixels < 0:
            raise ValueError("screen dimensions must be positive and tolerance nonnegative")
        self.total = 0
        self.within_tolerance = 0
        self.errors = []

    def map_normalized(self, x, y):
        x = min(1.0, max(0.0, float(x)))
        y = min(1.0, max(0.0, float(y)))
        return round(x * (self.screen_width - 1)), round(y * (self.screen_height - 1))

    def record(self, expected, actual):
        ex, ey = expected
        ax, ay = actual
        error = ((float(ax) - float(ex)) ** 2 + (float(ay) - float(ey)) ** 2) ** 0.5
        self.total += 1
        self.errors.append(error)
        if error <= self.tolerance_pixels:
            self.within_tolerance += 1
        return {"error_pixels": error, "within_tolerance": error <= self.tolerance_pixels}

    def summary(self):
        return {
            "samples": self.total,
            "mean_error_pixels": sum(self.errors) / self.total if self.total else 0.0,
            "max_error_pixels": max(self.errors) if self.errors else 0.0,
            "precision_rate": self.within_tolerance / self.total if self.total else 0.0,
        }

    def reset(self):
        self.total = self.within_tolerance = 0
        self.errors.clear()


def create_virtual_mouse_diagnostics(screen_width, screen_height, **kwargs):
    return VirtualMouseDiagnostics(screen_width, screen_height, **kwargs)
