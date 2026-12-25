"""Tests for voice recognition diagnostics."""

import pytest
from app.core.voice_recognition_diagnostics import VoiceRecognitionDiagnostics


def test_exact_command_match_is_correct():
    result = VoiceRecognitionDiagnostics().add_result("open browser", "open browser", 0.9)
    assert result["matched"]


def test_recognition_accuracy_tracks_correct_and_incorrect_samples():
    diagnostics = VoiceRecognitionDiagnostics()
    diagnostics.add_result("open browser", "open browser")
    diagnostics.add_result("close window", "open window")
    assert diagnostics.summary()["accuracy"] == pytest.approx(0.5)


def test_text_matching_ignores_case_and_surrounding_whitespace():
    result = VoiceRecognitionDiagnostics().add_result("  Open Browser ", "open browser")
    assert result["matched"]


def test_confidence_is_recorded():
    diagnostics = VoiceRecognitionDiagnostics()
    diagnostics.add_result("hello", "hello", 0.75)
    assert diagnostics.summary()["mean_confidence"] == pytest.approx(0.75)


def test_invalid_confidence_is_rejected():
    with pytest.raises(ValueError):
        VoiceRecognitionDiagnostics().add_result("hello", "hello", 1.2)


def test_empty_summary_returns_zero_metrics():
    summary = VoiceRecognitionDiagnostics().summary()
    assert summary["accuracy"] == 0.0
    assert summary["mean_confidence"] == 0.0


def test_reset_clears_recorded_samples():
    diagnostics = VoiceRecognitionDiagnostics()
    diagnostics.add_result("hello", "hello", 1.0)
    diagnostics.reset()
    assert diagnostics.summary()["total_samples"] == 0


def test_factory_returns_diagnostics_instance():
    from app.core.voice_recognition_diagnostics import create_voice_recognition_diagnostics
    assert isinstance(create_voice_recognition_diagnostics(), VoiceRecognitionDiagnostics)
