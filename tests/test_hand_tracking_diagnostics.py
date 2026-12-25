"""Tests for hand tracking diagnostics using synthetic landmarks."""

import pytest
from app.core.hand_tracking_diagnostics import HandTrackingDiagnostics


def test_valid_hand_landmarks_are_detected():
    result = HandTrackingDiagnostics().evaluate([(0, 0, 0)] * 21)
    assert result["detected"] and result["valid"]
    assert result["landmark_count"] == 21


def test_insufficient_landmarks_are_invalid():
    result = HandTrackingDiagnostics().evaluate([(0, 0, 0)] * 5)
    assert result["detected"] and not result["valid"]


def test_none_landmarks_count_as_missing_frame():
    result = HandTrackingDiagnostics().evaluate(None)
    assert not result["detected"]
    assert result["missing_frames"] == 1


def test_tracking_lost_after_configured_missing_frame_limit():
    diagnostics = HandTrackingDiagnostics(max_missing_frames=2)
    diagnostics.evaluate(None)
    diagnostics.evaluate(None)
    assert diagnostics.evaluate(None)["tracking_lost"]


def test_valid_landmarks_reset_missing_frame_counter():
    diagnostics = HandTrackingDiagnostics(max_missing_frames=1)
    diagnostics.evaluate(None)
    result = diagnostics.evaluate([(0, 0, 0)] * 21)
    assert result["valid"]
    assert result["missing_frames"] == 0
    assert not result["tracking_lost"]


def test_custom_landmark_minimum_is_supported():
    result = HandTrackingDiagnostics(min_landmarks=4).evaluate([1, 2, 3, 4])
    assert result["valid"]


def test_rejects_invalid_configuration():
    with pytest.raises(ValueError):
        HandTrackingDiagnostics(min_landmarks=0)


def test_tracking_loss_state_is_reported_in_result():
    diagnostics = HandTrackingDiagnostics(max_missing_frames=0)
    result = diagnostics.evaluate(None)
    assert result["tracking_lost"]
