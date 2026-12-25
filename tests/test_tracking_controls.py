"""Tests for VisionX tracking controls."""

import pytest

pytest.importorskip("PySide6")
from PySide6.QtWidgets import QApplication, QWidget, QPushButton

from app.ui.tracking_controls import create_tracking_controls


@pytest.fixture(scope="module")
def app():
    instance = QApplication.instance() or QApplication([])
    yield instance


def test_returns_widget(app):
    assert isinstance(create_tracking_controls(), QWidget)


def test_object_name(app):
    assert create_tracking_controls().objectName() == "trackingControls"


def test_initial_state_and_buttons(app):
    panel = create_tracking_controls()
    assert panel.state == "stopped"
    assert panel.state_label.text() == "Stopped"
    assert isinstance(panel.start_button, QPushButton)
    assert panel.start_button.isEnabled()
    assert not panel.stop_button.isEnabled()


def test_start_tracking(app):
    panel = create_tracking_controls()
    panel.start_button.click()
    assert panel.state == "running"
    assert panel.state_label.text() == "Running"
    assert panel.stop_button.isEnabled()
    assert panel.pause_button.isEnabled()


def test_pause_and_resume(app):
    panel = create_tracking_controls()
    panel.start_tracking()
    panel.pause_button.click()
    assert panel.state == "paused"
    assert panel.state_label.text() == "Paused"
    assert panel.resume_button.isEnabled()
    panel.resume_button.click()
    assert panel.state == "running"


def test_stop_tracking(app):
    panel = create_tracking_controls()
    panel.start_tracking()
    panel.stop_button.click()
    assert panel.state == "stopped"
    assert panel.state_label.text() == "Stopped"
    assert panel.start_button.isEnabled()


def test_pause_when_stopped_does_nothing(app):
    panel = create_tracking_controls()
    panel.pause_tracking()
    assert panel.state == "stopped"


def test_resume_when_not_paused_does_nothing(app):
    panel = create_tracking_controls()
    panel.resume_tracking()
    assert panel.state == "stopped"
