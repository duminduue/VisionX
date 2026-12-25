"""Diagnostics for facial movement recognition."""

from __future__ import annotations


class FacialMovementDiagnostics:
    def __init__(self):
        self.samples = []

    def add_result(self, expected, recognized, confidence=0.0):
        expected_label = str(expected).strip().lower()
        recognized_label = str(recognized).strip().lower()
        confidence = float(confidence)
        if not 0.0 <= confidence <= 1.0:
            raise ValueError("confidence must be between 0 and 1")
        matched = expected_label == recognized_label
        self.samples.append({"matched": matched, "confidence": confidence})
        return {"matched": matched, "confidence": confidence}

    def summary(self):
        total = len(self.samples)
        correct = sum(item["matched"] for item in self.samples)
        return {
            "total_samples": total,
            "correct_samples": correct,
            "accuracy": correct / total if total else 0.0,
            "mean_confidence": (
                sum(item["confidence"] for item in self.samples) / total
                if total else 0.0
            ),
        }

    def reset(self):
        self.samples.clear()


def create_facial_movement_diagnostics():
    return FacialMovementDiagnostics()
