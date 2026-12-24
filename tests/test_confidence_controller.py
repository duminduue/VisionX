"""Tests for confidence-aware unified input filtering."""

import pytest

from app.core.confidence_controller import ConfidenceController
from app.core.unified_input import InputAction, InputSource, UnifiedInput


def make_event(action=InputAction.MOVE_CURSOR, confidence=0.8):
    return UnifiedInput(
        source=InputSource.GESTURE,
        action=action,
        confidence=confidence,
        payload={},
    )


def test_default_threshold_is_point_six():
    controller = ConfidenceController()

    assert controller.minimum_confidence == 0.6


def test_accepts_event_at_threshold():
    assert ConfidenceController(0.7).accepts(make_event(confidence=0.7))


def test_rejects_event_below_threshold():
    assert not ConfidenceController(0.7).accepts(make_event(confidence=0.69))


def test_accepts_event_above_threshold():
    assert ConfidenceController(0.7).accepts(make_event(confidence=0.95))


def test_action_specific_threshold_overrides_default():
    controller = ConfidenceController(
        0.5,
        {InputAction.LEFT_CLICK: 0.9},
    )

    assert not controller.accepts(make_event(InputAction.LEFT_CLICK, 0.8))
    assert controller.accepts(make_event(InputAction.LEFT_CLICK, 0.9))
    assert controller.accepts(make_event(InputAction.MOVE_CURSOR, 0.5))


def test_filter_events_returns_only_accepted_events():
    controller = ConfidenceController(0.6)
    accepted = make_event(confidence=0.9)
    rejected = make_event(confidence=0.2)

    assert controller.filter_events([accepted, rejected]) == [accepted]


@pytest.mark.parametrize("threshold", [-0.1, 1.1, "high", None])
def test_invalid_default_threshold_is_rejected(threshold):
    with pytest.raises(ValueError):
        ConfidenceController(threshold)


@pytest.mark.parametrize("threshold", [-0.2, 1.5])
def test_invalid_action_threshold_is_rejected(threshold):
    with pytest.raises(ValueError):
        ConfidenceController(0.5, {InputAction.LEFT_CLICK: threshold})
