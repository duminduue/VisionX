"""Tests for VisionX eye calibration panel."""

import pytest

pytest.importorskip("PySide6")
from PySide6.QtWidgets import QApplication, QWidget, QPushButton, QProgressBar

from app.ui.eye_calibration_panel import create_eye_calibration_panel


@pytest.fixture(scope="module")
def app():
    instance = QApplication.instance() or QApplication([])
    yield instance


def test_returns_widget(app):
    assert isinstance(create_eye_calibration_panel(), QWidget)


def test_has_object_name(app):
    assert create_eye_calibration_panel().objectName() == "eyeCalibrationPanel"


def test_initial_ready_state(app):
    panel = create_eye_calibration_panel()
    assert panel.status_label.text() == "Calibration ready"
    assert panel.progress.value() == 0
    assert not panel.next_button.isEnabled()


def test_has_nine_calibration_points(app):
    assert len(create_eye_calibration_panel().points) == 9


def test_has_progress_bar(app):
    assert isinstance(create_eye_calibration_panel().progress, QProgressBar)


def test_start_calibration_enables_capture(app):
    panel = create_eye_calibration_panel()
    panel.start_calibration()
    assert panel.next_button.isEnabled()
    assert panel.status_label.text() == "Calibration started — point 1 of 9"


def test_capture_point_advances_progress(app):
    panel = create_eye_calibration_panel()
    panel.start_calibration()
    assert panel.capture_point() is True
    assert panel.progress.value() == 1
    assert panel.status_label.text() == "Calibration progress — point 2 of 9"


def test_nine_captures_complete_calibration(app):
    panel = create_eye_calibration_panel()
    panel.start_calibration()
    for _ in range(9):
        panel.capture_point()
    assert panel.progress.value() == 9
    assert panel.status_label.text() == "Calibration complete"
    assert not panel.next_button.isEnabled()


def test_capture_after_completion_returns_false(app):
    panel = create_eye_calibration_panel()
    panel.start_calibration()
    for _ in range(9):
        panel.capture_point()
    assert panel.capture_point() is False


def test_reset_restores_initial_state(app):
    panel = create_eye_calibration_panel()
    panel.start_calibration()
    panel.capture_point()
    panel.reset_calibration()
    assert panel.progress.value() == 0
    assert panel.status_label.text() == "Calibration ready"
    assert not panel.next_button.isEnabled()
