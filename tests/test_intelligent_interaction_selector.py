"""Tests for VisionX intelligent interaction selection."""

import pytest
from app.ai.intelligent_interaction_selector import IntelligentInteractionSelector


def test_selects_first_available_confident_modality():
    selector = IntelligentInteractionSelector()
    assert selector.select({
        "voice": {"available": True, "confidence": 0.9},
        "gesture": {"available": True, "confidence": 0.8},
    }) == "voice"


def test_skips_unavailable_modality():
    selector = IntelligentInteractionSelector()
    assert selector.select({
        "voice": {"available": False, "confidence": 0.99},
        "gesture": {"available": True, "confidence": 0.8},
    }) == "gesture"


def test_skips_low_confidence_modality():
    selector = IntelligentInteractionSelector()
    assert selector.select({
        "voice": {"available": True, "confidence": 0.2},
        "gesture": {"available": True, "confidence": 0.8},
    }) == "gesture"


def test_returns_none_when_no_candidate_qualifies():
    assert IntelligentInteractionSelector().select({
        "voice": {"available": True, "confidence": 0.2},
    }) is None


def test_custom_priority_order():
    selector = IntelligentInteractionSelector(priority=("eye", "gesture"))
    assert selector.select({
        "gesture": {"available": True, "confidence": 0.8},
        "eye": {"available": True, "confidence": 0.8},
    }) == "eye"


def test_custom_confidence_threshold():
    selector = IntelligentInteractionSelector(confidence_threshold=0.9)
    assert selector.select({"voice": {"available": True, "confidence": 0.85}}) is None


def test_accepts_confidence_equal_to_threshold():
    selector = IntelligentInteractionSelector(confidence_threshold=0.6)
    assert selector.select({"voice": {"available": True, "confidence": 0.6}}) == "voice"


def test_rejects_invalid_threshold():
    with pytest.raises(ValueError):
        IntelligentInteractionSelector(confidence_threshold=1.5)


def test_ignores_non_finite_confidence():
    assert IntelligentInteractionSelector().select({
        "voice": {"available": True, "confidence": float("nan")},
    }) is None


def test_empty_candidates_return_none():
    assert IntelligentInteractionSelector().select({}) is None
