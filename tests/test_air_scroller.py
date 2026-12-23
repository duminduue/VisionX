"""Unit tests for air scrolling movement conversion."""

import pytest

from app.control.air_scroller import AirScroller


def test_first_position_sets_anchor_without_scroll():
    scroller = AirScroller()
    assert scroller.update(0.5) == 0


def test_upward_hand_motion_scrolls_up():
    scroller = AirScroller(threshold=0.05)
    scroller.update(0.5)
    assert scroller.update(0.4) > 0


def test_downward_hand_motion_scrolls_down():
    scroller = AirScroller(threshold=0.05)
    scroller.update(0.5)
    assert scroller.update(0.6) < 0


def test_small_motion_does_not_scroll():
    scroller = AirScroller(threshold=0.05)
    scroller.update(0.5)
    assert scroller.update(0.52) == 0


def test_larger_motion_produces_multiple_scroll_steps():
    scroller = AirScroller(threshold=0.05, scroll_amount=100)
    scroller.update(0.5)
    assert scroller.update(0.35) == 300


def test_reset_clears_anchor():
    scroller = AirScroller()
    scroller.update(0.5)
    scroller.reset()
    assert scroller.update(0.2) == 0


@pytest.mark.parametrize("y", [-0.1, 1.1])
def test_rejects_out_of_range_position(y):
    with pytest.raises(ValueError):
        AirScroller().update(y)


def test_rejects_invalid_threshold_or_amount():
    with pytest.raises(ValueError):
        AirScroller(threshold=0)
    with pytest.raises(ValueError):
        AirScroller(scroll_amount=0)
