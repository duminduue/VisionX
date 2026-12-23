"""Unit tests for gesture zoom detector."""

import pytest

from app.control.gesture_zoom import GestureZoom


def test_first_distance_sets_baseline():
    zoom = GestureZoom()
    assert zoom.update(0.3) == 0


def test_increasing_distance_emits_zoom_in():
    zoom = GestureZoom(threshold=0.1)
    zoom.update(0.3)
    assert zoom.update(0.45) == 1


def test_decreasing_distance_emits_zoom_out():
    zoom = GestureZoom(threshold=0.1)
    zoom.update(0.3)
    assert zoom.update(0.15) == -1


def test_change_below_threshold_emits_no_command():
    zoom = GestureZoom(threshold=0.1)
    zoom.update(0.3)
    assert zoom.update(0.35) == 0


def test_custom_zoom_step_is_used():
    zoom = GestureZoom(threshold=0.1, step=3)
    zoom.update(0.3)
    assert zoom.update(0.5) == 3


def test_baseline_updates_after_zoom_command():
    zoom = GestureZoom(threshold=0.1)
    zoom.update(0.3)
    assert zoom.update(0.5) == 1
    assert zoom.update(0.55) == 0


def test_reset_clears_baseline():
    zoom = GestureZoom()
    zoom.update(0.3)
    zoom.reset()
    assert zoom.update(0.7) == 0


@pytest.mark.parametrize("distance", [-0.1, -1])
def test_negative_distance_is_rejected(distance):
    with pytest.raises(ValueError):
        GestureZoom().update(distance)


def test_invalid_threshold_and_step_are_rejected():
    with pytest.raises(ValueError):
        GestureZoom(threshold=0)
    with pytest.raises(ValueError):
        GestureZoom(step=0)
