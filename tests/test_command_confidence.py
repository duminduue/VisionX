"""Tests for VisionX command confidence evaluation."""

import pytest
from app.ai.command_confidence import CommandConfidenceEvaluator


def test_accepts_score_above_threshold():
    assert CommandConfidenceEvaluator().decision(0.9) == "accept"


def test_accepts_score_equal_to_threshold():
    assert CommandConfidenceEvaluator(threshold=0.7).decision(0.7) == "accept"


def test_rejects_low_score():
    assert CommandConfidenceEvaluator().decision(0.2) == "reject"


def test_marks_borderline_score_for_review():
    assert CommandConfidenceEvaluator(threshold=0.7).decision(0.6) == "review"


def test_is_confident_returns_boolean():
    evaluator = CommandConfidenceEvaluator()
    assert evaluator.is_confident(0.8) is True
    assert evaluator.is_confident(0.4) is False


def test_evaluate_returns_valid_score():
    assert CommandConfidenceEvaluator().evaluate(0.55) == 0.55


def test_invalid_string_score_is_rejected():
    assert CommandConfidenceEvaluator().decision("unknown") == "reject"


def test_out_of_range_score_is_rejected():
    assert CommandConfidenceEvaluator().evaluate(1.5) is None


def test_nan_score_is_rejected():
    assert CommandConfidenceEvaluator().evaluate(float("nan")) is None


def test_rejects_invalid_threshold():
    with pytest.raises(ValueError):
        CommandConfidenceEvaluator(threshold=2.0)
