"""Unit tests for exponential cursor smoothing."""

import pytest

from app.control.cursor_smoother import CursorSmoother


def test_first_position_is_returned_without_lag():
    smoother = CursorSmoother()
    assert smoother.smooth(100, 200) == (100, 200)


def test_smoothing_moves_toward_target_gradually():
    smoother = CursorSmoother(alpha=0.5)
    smoother.smooth(0, 0)
    assert smoother.smooth(100, 100) == (50, 50)
    assert smoother.smooth(100, 100) == (75, 75)


def test_alpha_one_follows_target_immediately():
    smoother = CursorSmoother(alpha=1.0)
    smoother.smooth(10, 20)
    assert smoother.smooth(90, 80) == (90, 80)


def test_reset_reinitializes_position():
    smoother = CursorSmoother(alpha=0.25)
    smoother.smooth(0, 0)
    smoother.smooth(100, 100)
    smoother.reset()
    assert smoother.smooth(500, 300) == (500, 300)


@pytest.mark.parametrize("alpha", [0, -0.1, 1.1])
def test_invalid_alpha_is_rejected(alpha):
    with pytest.raises(ValueError):
        CursorSmoother(alpha=alpha)
