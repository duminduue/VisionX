"""Stability tests for cursor smoothing and bounded movement."""

import pytest

from app.control.cursor_mapper import CursorMapper
from app.control.cursor_smoother import CursorSmoother


def test_smoother_reduces_jitter_between_nearby_points():
    smoother = CursorSmoother(alpha=0.25)
    smoother.smooth(500, 500)
    smooth_x, smooth_y = smoother.smooth(540, 460)
    assert (smooth_x, smooth_y) == (510, 490)


def test_smoother_output_moves_gradually_toward_target():
    smoother = CursorSmoother(alpha=0.2)
    smoother.smooth(0, 0)
    x, y = smoother.smooth(100, 100)
    assert 0 < x < 100
    assert 0 < y < 100
    assert (x, y) == (20, 20)


def test_mapper_keeps_cursor_inside_screen_bounds():
    mapper = CursorMapper(screen_width=1280, screen_height=720)
    for x, y in ((0, 0), (1, 1), (0.5, 0.5), (0.01, 0.99)):
        px, py = mapper.map_coordinates(x, y)
        assert 0 <= px < 1280
        assert 0 <= py < 720


def test_smoother_reset_restarts_from_new_point():
    smoother = CursorSmoother(alpha=0.2)
    smoother.smooth(100, 100)
    smoother.smooth(900, 900)
    smoother.reset()
    assert smoother.smooth(700, 300) == (700, 300)
