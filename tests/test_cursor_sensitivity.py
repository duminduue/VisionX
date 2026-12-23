"""Tests for configurable cursor sensitivity."""

import pytest

from app.control.cursor_sensitivity import CursorSensitivity


def test_default_sensitivity_preserves_coordinates():
    sensitivity = CursorSensitivity()
    assert sensitivity.apply(0.2, 0.8) == pytest.approx((0.2, 0.8))


def test_higher_sensitivity_expands_movement_from_center():
    sensitivity = CursorSensitivity(2.0)
    assert sensitivity.apply(0.25, 0.75) == pytest.approx((0.0, 1.0))


def test_lower_sensitivity_reduces_movement():
    sensitivity = CursorSensitivity(0.5)
    assert sensitivity.apply(0.0, 1.0) == pytest.approx((0.25, 0.75))


def test_center_remains_center_for_any_valid_sensitivity():
    sensitivity = CursorSensitivity(2.5)
    assert sensitivity.apply(0.5, 0.5) == pytest.approx((0.5, 0.5))


def test_output_is_clamped_to_normalized_range():
    sensitivity = CursorSensitivity(3.0)
    x, y = sensitivity.apply(0.1, 0.9)
    assert 0.0 <= x <= 1.0
    assert 0.0 <= y <= 1.0


@pytest.mark.parametrize("value", [0.24, 3.01, 0, -1])
def test_rejects_out_of_range_sensitivity(value):
    with pytest.raises(ValueError):
        CursorSensitivity(value)


def test_sensitivity_can_be_updated():
    sensitivity = CursorSensitivity(1.0)
    sensitivity.set_sensitivity(1.5)
    assert sensitivity.sensitivity == 1.5
