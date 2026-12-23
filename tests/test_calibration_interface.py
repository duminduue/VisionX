"""Tests for the gaze calibration target sequence."""

import pytest

from app.eye_tracking.calibration_interface import CalibrationInterface
from app.eye_tracking.gaze_estimator import GazeDirection


def test_starts_at_first_target_and_reports_progress():
    session = CalibrationInterface()
    assert session.current_target == (0.1, 0.1)
    assert session.progress == (0, 9)
    assert not session.is_complete


def test_record_advances_target_and_progress():
    session = CalibrationInterface()
    recorded = session.record_current(GazeDirection(0.2, 0.2))
    assert recorded == (0.1, 0.1)
    assert session.current_target == (0.5, 0.1)
    assert session.progress == (1, 9)


def test_finish_requires_all_targets():
    with pytest.raises(RuntimeError):
        CalibrationInterface().finish()


def test_complete_session_builds_profile():
    session = CalibrationInterface()
    for target_x, target_y in session.TARGETS:
        session.record_current(GazeDirection(target_x, target_y))
    assert session.is_complete
    assert session.current_target is None
    profile = session.finish()
    assert profile.min_x == 0.1
    assert profile.max_x == 0.9
    assert profile.min_y == 0.1
    assert profile.max_y == 0.9


def test_cannot_record_after_completion():
    session = CalibrationInterface()
    for target in session.TARGETS:
        session.record_current(GazeDirection(*target))
    with pytest.raises(RuntimeError):
        session.record_current(GazeDirection(0.5, 0.5))


def test_restart_clears_samples_and_progress():
    session = CalibrationInterface()
    session.record_current(GazeDirection(0.2, 0.2))
    session.restart()
    assert session.progress == (0, 9)
    assert session.current_target == (0.1, 0.1)
    assert session.calibration.samples == ()
