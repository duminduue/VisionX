"""Diagnostics for gesture recognition predictions and accuracy metrics."""

from __future__ import annotations


class GestureRecognitionDiagnostics:
    def __init__(self):
        self.total = 0
        self.correct = 0
        self.invalid = 0
        self.confidence_sum = 0.0

    def record(self, predicted, expected, confidence=1.0):
        self.total += 1
        try:
            score = float(confidence)
        except (TypeError, ValueError):
            score = -1.0
        if not 0.0 <= score <= 1.0:
            self.invalid += 1
            score = 0.0
        self.confidence_sum += score
        matched = predicted == expected
        if matched:
            self.correct += 1
        return {"correct": matched, "confidence_valid": 0.0 <= float(confidence) <= 1.0
                if isinstance(confidence, (int, float)) else False}

    def summary(self):
        return {
            "total": self.total,
            "correct": self.correct,
            "invalid_confidence": self.invalid,
            "accuracy": self.correct / self.total if self.total else 0.0,
            "mean_confidence": self.confidence_sum / self.total if self.total else 0.0,
        }

    def reset(self):
        self.total = self.correct = self.invalid = 0
        self.confidence_sum = 0.0


def create_gesture_recognition_diagnostics():
    return GestureRecognitionDiagnostics()
