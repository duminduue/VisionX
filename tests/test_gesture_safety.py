"""Unit tests for gesture safety gate."""

import pytest

from app.gestures.gesture_safety import GestureSafety


def test_all_conditions_allow_action():
    safety = GestureSafety()
    assert safety.allow_action(
        gesture_mode_active=True,
        tracking_active=True,
        confidence=0.9,
        gesture="open_palm",
    )


def test_inactive_gesture_mode_blocks_action():
    safety = GestureSafety()
    assert not safety.allow_action(
        gesture_mode_active=False,
        tracking_active=True,
        confidence=0.9,
        gesture="open_palm",
    )


def test_inactive_tracking_blocks_action():
    safety = GestureSafety()
    assert not safety.allow_action(
        gesture_mode_active=True,
        tracking_active=False,
        confidence=0.9,
        gesture="open_palm",
    )


def test_low_confidence_blocks_action():
    safety = GestureSafety(min_confidence=0.8)
    assert not safety.allow_action(
        gesture_mode_active=True,
        tracking_active=True,
        confidence=0.7,
        gesture="open_palm",
    )


def test_unknown_or_missing_gesture_blocks_action():
    safety = GestureSafety()
    assert not safety.allow_action(
        gesture_mode_active=True,
        tracking_active=True,
        confidence=0.9,
        gesture="unknown",
    )
    assert not safety.allow_action(
        gesture_mode_active=True,
        tracking_active=True,
        confidence=0.9,
    )


@pytest.mark.parametrize("confidence", [-0.1, 1.1])
def test_invalid_confidence_blocks_action(confidence):
    safety = GestureSafety()
    assert not safety.allow_action(
        gesture_mode_active=True,
        tracking_active=True,
        confidence=confidence,
        gesture="open_palm",
    )


@pytest.mark.parametrize("threshold", [-0.1, 1.1])
def test_invalid_minimum_confidence_is_rejected(threshold):
    with pytest.raises(ValueError):
        GestureSafety(min_confidence=threshold)


def test_confidence_at_threshold_is_allowed():
    safety = GestureSafety(min_confidence=0.75)
    assert safety.allow_action(
        gesture_mode_active=True,
        tracking_active=True,
        confidence=0.75,
        gesture="point",
    )
