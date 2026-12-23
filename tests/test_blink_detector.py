"""Unit tests for eye blink detection."""

import pytest

from app.eye_tracking.blink_detector import BlinkDetector


def test_closed_then_reopened_eyes_detect_blink():
    detector = BlinkDetector()
    assert not detector.update(0.15, 0.16)
    assert detector.update(0.28, 0.27)


def test_open_eyes_do_not_trigger_blink():
    detector = BlinkDetector()
    assert not detector.update(0.3, 0.3)
    assert not detector.update(0.32, 0.31)


def test_blink_requires_both_eyes_closed_and_reopened():
    detector = BlinkDetector()
    assert not detector.update(0.15, 0.25)
    assert not detector.update(0.3, 0.3)
    assert not detector.update(0.15, 0.15)
    assert not detector.update(0.3, 0.15)
    assert detector.update(0.3, 0.3)


def test_blink_triggers_only_once_per_close_open_cycle():
    detector = BlinkDetector()
    detector.update(0.1, 0.1)
    assert detector.update(0.3, 0.3)
    assert not detector.update(0.3, 0.3)


def test_reset_clears_pending_blink():
    detector = BlinkDetector()
    detector.update(0.1, 0.1)
    detector.reset()
    assert not detector.update(0.3, 0.3)


def test_negative_ear_rejected():
    with pytest.raises(ValueError):
        BlinkDetector().update(-0.1, 0.2)


def test_invalid_thresholds_rejected():
    with pytest.raises(ValueError):
        BlinkDetector(closed_threshold=0)
    with pytest.raises(ValueError):
        BlinkDetector(closed_threshold=0.2, open_threshold=0.2)
