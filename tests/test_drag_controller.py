"""Tests for virtual mouse drag controller."""

import pytest

from app.control.drag_controller import DragController


class FakeBackend:
    def __init__(self):
        self.down_count = 0
        self.up_count = 0

    def mouse_down(self):
        self.down_count += 1

    def mouse_up(self):
        self.up_count += 1


def test_drag_starts_and_sets_state():
    backend = FakeBackend()
    drag = DragController(backend)
    assert drag.start_drag()
    assert drag.dragging
    assert backend.down_count == 1


def test_repeated_start_does_not_press_again():
    backend = FakeBackend()
    drag = DragController(backend)
    assert drag.start_drag()
    assert not drag.start_drag()
    assert backend.down_count == 1


def test_stop_drag_releases_button_and_state():
    backend = FakeBackend()
    drag = DragController(backend)
    drag.start_drag()
    assert drag.stop_drag()
    assert not drag.dragging
    assert backend.up_count == 1


def test_stop_when_not_dragging_is_noop():
    backend = FakeBackend()
    drag = DragController(backend)
    assert not drag.stop_drag()
    assert backend.up_count == 0


def test_cancel_releases_active_drag():
    backend = FakeBackend()
    drag = DragController(backend)
    drag.start_drag()
    assert drag.cancel()
    assert not drag.dragging
    assert backend.up_count == 1


def test_cancel_when_idle_is_noop():
    drag = DragController(FakeBackend())
    assert not drag.cancel()


def test_backend_requires_mouse_down_and_up():
    with pytest.raises(TypeError):
        DragController(object())
