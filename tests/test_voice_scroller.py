"""Tests for voice-controlled scrolling."""

from app.voice.voice_scroller import VoiceScroller


def test_scroll_up_sends_positive_amount():
    calls = []
    result = VoiceScroller(scroll=lambda amount: calls.append(amount)).scroll_up(4)

    assert result.success
    assert result.direction == "up"
    assert calls == [4]


def test_scroll_down_sends_negative_amount():
    calls = []
    result = VoiceScroller(scroll=lambda amount: calls.append(amount)).scroll_down(2)

    assert result.success
    assert result.direction == "down"
    assert calls == [-2]


def test_invalid_direction_is_rejected():
    calls = []
    result = VoiceScroller(scroll=lambda amount: calls.append(amount)).scroll("left")

    assert not result.success
    assert calls == []


def test_amount_below_minimum_is_rejected():
    calls = []
    result = VoiceScroller(scroll=lambda amount: calls.append(amount)).scroll_up(0)

    assert not result.success
    assert calls == []


def test_amount_above_maximum_is_rejected():
    calls = []
    result = VoiceScroller(scroll=lambda amount: calls.append(amount)).scroll_down(11)

    assert not result.success
    assert calls == []


def test_non_integer_amount_is_rejected():
    result = VoiceScroller(scroll=lambda amount: None).scroll_up("lots")

    assert not result.success
    assert "integer" in result.message.lower()


def test_scroll_backend_error_is_reported():
    def failing_scroll(amount):
        raise OSError("input unavailable")

    result = VoiceScroller(scroll=failing_scroll).scroll_up()

    assert not result.success
    assert "scroll failed" in result.message.lower()
