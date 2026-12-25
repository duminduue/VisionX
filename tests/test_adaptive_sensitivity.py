"""Tests for VisionX adaptive sensitivity."""

import pytest
from app.ai.adaptive_sensitivity import AdaptiveSensitivity


def test_initial_sensitivity_is_configurable():
    assert AdaptiveSensitivity(initial=1.3).value == 1.3


def test_low_confidence_increases_sensitivity():
    controller = AdaptiveSensitivity()
    assert controller.update(0.3) == pytest.approx(1.1)


def test_high_confidence_reduces_sensitivity():
    controller = AdaptiveSensitivity()
    assert controller.update(0.95) == pytest.approx(0.9)


def test_sensitivity_stays_within_maximum():
    controller = AdaptiveSensitivity(initial=1.9, maximum=2.0)
    for _ in range(20):
        controller.update(0.1)
    assert controller.value <= 2.0


def test_sensitivity_stays_within_minimum():
    controller = AdaptiveSensitivity(initial=0.6, minimum=0.5)
    for _ in range(20):
        controller.update(0.99)
    assert controller.value >= 0.5


def test_rejects_confidence_out_of_range():
    with pytest.raises(ValueError):
        AdaptiveSensitivity().update(1.2)


def test_rejects_non_finite_confidence():
    with pytest.raises(ValueError):
        AdaptiveSensitivity().update(float("nan"))


def test_recent_average_tracks_confidence():
    controller = AdaptiveSensitivity()
    controller.update(0.4)
    controller.update(0.6)
    assert controller.recent_average == pytest.approx(0.5)


def test_reset_restores_value_and_clears_history():
    controller = AdaptiveSensitivity()
    controller.update(0.2)
    assert controller.reset(1.2) == 1.2
    assert controller.recent_average is None


def test_rejects_invalid_bounds():
    with pytest.raises(ValueError):
        AdaptiveSensitivity(minimum=2.0, maximum=1.0)
