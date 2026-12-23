"""Tests for speech recognition evaluation metrics."""

import pytest

from app.voice.recognition_accuracy import evaluate_recognition, word_error_rate


def test_identical_transcripts_have_zero_error():
    assert word_error_rate("open notepad", "open notepad") == 0.0


def test_single_substitution_error():
    assert word_error_rate("open notepad", "open calculator") == pytest.approx(0.5)


def test_single_deletion_error():
    assert word_error_rate("please open notepad", "open notepad") == pytest.approx(1 / 3)


def test_single_insertion_error():
    assert word_error_rate("open notepad", "please open notepad") == pytest.approx(0.5)


def test_empty_reference_and_empty_hypothesis():
    assert word_error_rate("", "") == 0.0


def test_empty_reference_with_hypothesis():
    assert word_error_rate("", "hello") == 1.0


def test_evaluation_reports_exact_match_and_accuracy():
    result = evaluate_recognition("Open Notepad", "open notepad")

    assert result.exact_match
    assert result.word_error_rate == 0.0
    assert result.word_accuracy == 1.0


def test_evaluation_reports_mismatch():
    result = evaluate_recognition("open notepad", "open calculator")

    assert not result.exact_match
    assert result.word_error_rate == pytest.approx(0.5)
    assert result.word_accuracy == pytest.approx(0.5)
