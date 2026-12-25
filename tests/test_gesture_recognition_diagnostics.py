"""Tests for gesture recognition diagnostics."""

import pytest
from app.core.gesture_recognition_diagnostics import GestureRecognitionDiagnostics


def test_records_correct_prediction():
    metrics = GestureRecognitionDiagnostics()
    assert metrics.record("open_palm", "open_palm")["correct"]
    assert metrics.summary()["accuracy"] == 1.0


def test_records_incorrect_prediction():
    metrics = GestureRecognitionDiagnostics()
    metrics.record("fist", "open_palm")
    assert metrics.summary()["accuracy"] == 0.0


def test_accuracy_is_aggregated_across_predictions():
    metrics = GestureRecognitionDiagnostics()
    metrics.record("a", "a")
    metrics.record("b", "x")
    metrics.record("c", "c")
    assert metrics.summary()["accuracy"] == pytest.approx(2 / 3)


def test_mean_confidence_is_calculated():
    metrics = GestureRecognitionDiagnostics()
    metrics.record("a", "a", 0.8)
    metrics.record("b", "b", 0.6)
    assert metrics.summary()["mean_confidence"] == pytest.approx(0.7)


def test_invalid_confidence_is_counted_and_clamped():
    metrics = GestureRecognitionDiagnostics()
    metrics.record("a", "a", 1.5)
    summary = metrics.summary()
    assert summary["invalid_confidence"] == 1
    assert summary["mean_confidence"] == 0.0


def test_empty_summary_is_safe():
    summary = GestureRecognitionDiagnostics().summary()
    assert summary["total"] == 0
    assert summary["accuracy"] == 0.0


def test_reset_clears_all_metrics():
    metrics = GestureRecognitionDiagnostics()
    metrics.record("a", "a", 0.9)
    metrics.reset()
    assert metrics.summary()["total"] == 0
    assert metrics.summary()["mean_confidence"] == 0.0


def test_factory_creates_diagnostics_instance():
    assert isinstance(GestureRecognitionDiagnostics(), GestureRecognitionDiagnostics)
