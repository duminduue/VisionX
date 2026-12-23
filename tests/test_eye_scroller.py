"""Unit tests for eye gaze scrolling."""

import pytest

from app.eye_tracking.eye_scroller import EyeScroller


def test_first_sample_sets_baseline():
    scroller = EyeScroller()
    assert scroller.update(0.5) == 0


def test_downward_gaze_movement_emits_positive_scroll():
    scroller = EyeScroller(threshold=0.1, scroll_amount=4)
    scroller.update(0.4)
    assert scroller.update(0.6) == 4


def test_upward_gaze_movement_emits_negative_scroll():
    scroller = EyeScroller(threshold=0.1, scroll_amount=4)
    scroller.update(0.6)
    assert scroller.update(0.4) == -4


def test_small_movement_does_not_scroll():
    scroller = EyeScroller(threshold=0.1)
    scroller.update(0.5)
    assert scroller.update(0.55) == 0


def test_reset_clears_baseline():
    scroller = EyeScroller()
    scroller.update(0.5)
    scroller.reset()
    assert scroller.update(0.8) == 0


def test_invalid_gaze_value_rejected():
    with pytest.raises(ValueError):
        EyeScroller().update(1.1)


def test_invalid_settings_rejected():
    with pytest.raises(ValueError):
        EyeScroller(threshold=0)
    with pytest.raises(ValueError):
        EyeScroller(scroll_amount=0)
