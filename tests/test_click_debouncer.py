"""Unit tests for click debounce behavior."""

import pytest

from app.control.click_debouncer import ClickDebouncer


class FakeClock:
    def __init__(self):
        self.now = 0.0

    def __call__(self):
        return self.now

    def advance(self, seconds):
        self.now += seconds


def test_first_click_is_allowed():
    debouncer = ClickDebouncer()
    assert debouncer.can_click()


def test_blocks_repeated_click_during_cooldown():
    clock = FakeClock()
    debouncer = ClickDebouncer(0.35, clock)
    assert debouncer.can_click()
    assert not debouncer.can_click()


def test_allows_click_after_cooldown():
    clock = FakeClock()
    debouncer = ClickDebouncer(0.35, clock)
    assert debouncer.can_click()
    clock.advance(0.36)
    assert debouncer.can_click()


def test_exact_cooldown_boundary_is_allowed():
    clock = FakeClock()
    debouncer = ClickDebouncer(0.35, clock)
    assert debouncer.can_click()
    clock.advance(0.35)
    assert debouncer.can_click()


def test_reset_allows_immediate_click():
    clock = FakeClock()
    debouncer = ClickDebouncer(1.0, clock)
    assert debouncer.can_click()
    debouncer.reset()
    assert debouncer.can_click()


def test_zero_cooldown_allows_each_click():
    clock = FakeClock()
    debouncer = ClickDebouncer(0.0, clock)
    assert debouncer.can_click()
    assert debouncer.can_click()


def test_negative_cooldown_is_rejected():
    with pytest.raises(ValueError):
        ClickDebouncer(-0.1)
