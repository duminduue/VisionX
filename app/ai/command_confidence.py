"""Confidence scoring and safe threshold decisions for VisionX AI commands."""

from __future__ import annotations

import math


class CommandConfidenceEvaluator:
    def __init__(self, threshold=0.65):
        threshold = float(threshold)
        if not math.isfinite(threshold) or not 0.0 <= threshold <= 1.0:
            raise ValueError("threshold must be between 0 and 1")
        self.threshold = threshold

    def evaluate(self, confidence):
        """Return a normalized confidence score, or None for invalid input."""
        try:
            score = float(confidence)
        except (TypeError, ValueError):
            return None
        return score if math.isfinite(score) and 0.0 <= score <= 1.0 else None

    def is_confident(self, confidence):
        score = self.evaluate(confidence)
        return score is not None and score >= self.threshold

    def decision(self, confidence):
        """Return accept, reject, or review for a command score."""
        score = self.evaluate(confidence)
        if score is None:
            return "reject"
        if score >= self.threshold:
            return "accept"
        if score >= max(0.0, self.threshold - 0.15):
            return "review"
        return "reject"


def create_command_confidence_evaluator(**kwargs):
    return CommandConfidenceEvaluator(**kwargs)
