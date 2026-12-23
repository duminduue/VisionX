"""Metrics and evaluation helpers for voice recognition accuracy."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class RecognitionEvaluation:
    reference_text: str
    recognized_text: str
    word_error_rate: float
    word_accuracy: float
    exact_match: bool


def _words(text: str) -> list[str]:
    return text.lower().strip().split()


def word_error_rate(reference: str, hypothesis: str) -> float:
    """Return word error rate (substitutions + insertions + deletions / reference words)."""
    ref = _words(reference)
    hyp = _words(hypothesis)
    if not ref:
        return 0.0 if not hyp else 1.0

    previous = list(range(len(hyp) + 1))
    for i, ref_word in enumerate(ref, start=1):
        current = [i]
        for j, hyp_word in enumerate(hyp, start=1):
            substitution_cost = 0 if ref_word == hyp_word else 1
            current.append(
                min(
                    previous[j] + 1,
                    current[j - 1] + 1,
                    previous[j - 1] + substitution_cost,
                )
            )
        previous = current

    return previous[-1] / len(ref)


def evaluate_recognition(reference: str, recognized: str) -> RecognitionEvaluation:
    """Compare a recognized phrase with its reference transcript."""
    rate = word_error_rate(reference, recognized)
    accuracy = max(0.0, 1.0 - rate)
    return RecognitionEvaluation(
        reference_text=reference,
        recognized_text=recognized,
        word_error_rate=rate,
        word_accuracy=accuracy,
        exact_match=_words(reference) == _words(recognized),
    )
