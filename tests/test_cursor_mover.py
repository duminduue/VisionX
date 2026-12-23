"""Tests for VisionX cursor movement using a fake backend."""

from app.control.cursor_mapper import CursorMapper
from app.control.hand_screen_converter import HandScreenConverter
from app.control.cursor_mover import CursorMover


class FakeCursorBackend:
    def __init__(self):
        self.positions = []

    def move_to(self, x, y):
        self.positions.append((x, y))


def test_cursor_mover_sends_converted_position_to_backend():
    converter = HandScreenConverter(1920, 1080)
    backend = FakeCursorBackend()
    mover = CursorMover(converter, backend)

    result = mover.move_from_landmark(0.5, 0.5)

    assert result == (960, 540)
    assert backend.positions == [(960, 540)]


def test_cursor_mover_tracks_multiple_landmark_positions():
    converter = HandScreenConverter(1000, 800, region=None)
    backend = FakeCursorBackend()
    mover = CursorMover(converter, backend)

    mover.move_from_landmark(0.1, 0.1)
    mover.move_from_landmark(0.9, 0.9)

    assert len(backend.positions) == 2
    assert backend.positions[0] == (0, 0)
    assert backend.positions[1] == (999, 799)


def test_cursor_mover_returns_last_requested_target():
    converter = HandScreenConverter(800, 600)
    backend = FakeCursorBackend()
    mover = CursorMover(converter, backend)

    target = mover.move_from_landmark(0.5, 0.5)

    assert target == backend.positions[-1]
