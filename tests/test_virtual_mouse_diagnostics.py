"""Tests for virtual mouse mapping and precision diagnostics."""

import pytest
from app.core.virtual_mouse_diagnostics import VirtualMouseDiagnostics


def test_normalized_top_left_maps_to_screen_origin():
    assert VirtualMouseDiagnostics(1920, 1080).map_normalized(0, 0) == (0, 0)


def test_normalized_bottom_right_maps_to_last_pixel():
    assert VirtualMouseDiagnostics(1920, 1080).map_normalized(1, 1) == (1919, 1079)


def test_normalized_values_are_clamped_to_screen():
    diagnostics = VirtualMouseDiagnostics(100, 50)
    assert diagnostics.map_normalized(-1, 2) == (0, 49)


def test_exact_cursor_position_has_zero_error():
    diagnostics = VirtualMouseDiagnostics(100, 100)
    assert diagnostics.record((10, 20), (10, 20))["error_pixels"] == 0


def test_precision_rate_uses_configured_tolerance():
    diagnostics = VirtualMouseDiagnostics(100, 100, tolerance_pixels=5)
    diagnostics.record((0, 0), (3, 4))
    diagnostics.record((0, 0), (6, 0))
    assert diagnostics.summary()["precision_rate"] == pytest.approx(0.5)


def test_mean_and_max_error_are_reported():
    diagnostics = VirtualMouseDiagnostics(100, 100)
    diagnostics.record((0, 0), (3, 4))
    diagnostics.record((0, 0), (0, 12))
    assert diagnostics.summary()["mean_error_pixels"] == pytest.approx(8.5)
    assert diagnostics.summary()["max_error_pixels"] == 12


def test_empty_summary_is_safe():
    assert VirtualMouseDiagnostics(10, 10).summary()["samples"] == 0


def test_reset_clears_precision_samples():
    diagnostics = VirtualMouseDiagnostics(100, 100)
    diagnostics.record((0, 0), (1, 1))
    diagnostics.reset()
    assert diagnostics.summary()["samples"] == 0


def test_rejects_invalid_screen_size():
    with pytest.raises(ValueError):
        VirtualMouseDiagnostics(0, 100)


def test_rejects_negative_tolerance():
    with pytest.raises(ValueError):
        VirtualMouseDiagnostics(100, 100, tolerance_pixels=-1)
