"""Diagnostics for voice recognition accuracy."""

from __future__ import annotations


class VoiceRecognitionDiagnostics:
    def __init__(self):
        self.samples = []

    def add_result(self, expected, recognized, confidence=0.0):
        expected_text = str(expected).strip().lower()
        recognized_text = str(recognized).strip().lower()
        confidence = float(confidence)
        if not 0.0 <= confidence <= 1.0:
            raise ValueError("confidence must be between 0 and 1")
        matched = expected_text == recognized_text
        self.samples.append({"matched": matched, "confidence": confidence})
        return {"matched": matched, "confidence": confidence}

    def summary(self):
        total = len(self.samples)
        correct = sum(sample["matched"] for sample in self.samples)
        return {
            "total_samples": total,
            "correct_samples": correct,
            "accuracy": correct / total if total else 0.0,
            "mean_confidence": (
                sum(sample["confidence"] for sample in self.samples) / total
                if total else 0.0
            ),
        }

    def reset(self):
        self.samples.clear()


def create_voice_recognition_diagnostics():
    return VoiceRecognitionDiagnostics()
