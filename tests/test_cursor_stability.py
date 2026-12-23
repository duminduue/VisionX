"""Stability tests for cursor smoothing and bounded movement."""

import pytest

from app.control.cursor_mapper import CursorMapper
from app.control.cursor_smoother import CursorSmoother


def test_smoother_reduces_jitter_between_nearby_points():
    smoother = CursorSmoother(alpha=0.25)
    smoother.update(0.5, 0.5)
    smooth_x, smooth_y = smoother.update(0.54, 0.46)
    assert smooth_x == pytest.approx(0.51)
    assert smooth_y == pytest.approx(0.49)


def test_smoother_output_moves_gradually_toward_target():
    smoother = CursorSmoother(alpha=0.2)
    smoother.update(0.0, 0.0)
    x, y = smoother.update(1.0, 1.0)
    assert 0.0 < x < 1.0
    assert 0.0 < y < 1.0


def test_mapper_keeps_cursor_inside_screen_bounds():
    mapper = CursorMapper(screen_width=1280, screen_height=720)
    for x, y in ((0, 0), (1, 1), (0.5, 0.5), (0.01, 0.99)):
        px, py = mapper.map_coordinates(x, y)
        assert 0 <= px < 1280
        assert 0 <= py < 720


def test_smoother_reset_restarts_from_new_point():
    smoother = CursorSmoother(alpha=0.2)
    smoother.update(0.1, 0.1)
    smoother.update(0.9, 0.9)
    smoother.reset()
    assert smoother.update(0.7, 0.3) == pytest.approx((0.7, 0.3))
