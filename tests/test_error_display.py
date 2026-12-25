"""Tests for VisionX error display panel."""

import pytest

pytest.importorskip("PySide6")
from PySide6.QtWidgets import QApplication, QWidget, QTextEdit

from app.ui.error_display import create_error_display


@pytest.fixture(scope="module")
def app():
    instance = QApplication.instance() or QApplication([])
    yield instance


def test_returns_widget(app):
    assert isinstance(create_error_display(), QWidget)


def test_object_name(app):
    assert create_error_display().objectName() == "errorDisplay"


def test_initial_state(app):
    panel = create_error_display()
    assert panel.latest_error.text() == "No errors"
    assert panel.history.toPlainText() == ""
    assert isinstance(panel.history, QTextEdit)


def test_displays_error_message(app):
    panel = create_error_display()
    panel.show_error("Camera unavailable")
    assert panel.latest_error.text() == "ERROR: Camera unavailable"
    assert "Camera unavailable" in panel.history.toPlainText()


def test_displays_error_details(app):
    panel = create_error_display()
    panel.show_error("Tracking failed", details="Sensor not detected")
    assert "Sensor not detected" in panel.history.toPlainText()


def test_appends_multiple_errors(app):
    panel = create_error_display()
    panel.show_error("First issue")
    panel.show_error("Second issue")
    history = panel.history.toPlainText()
    assert "First issue" in history
    assert "Second issue" in history


def test_clear_errors(app):
    panel = create_error_display()
    panel.show_error("Unexpected error")
    panel.clear_button.click()
    assert panel.latest_error.text() == "No errors"
    assert panel.history.toPlainText() == ""


def test_rejects_empty_error(app):
    panel = create_error_display()
    with pytest.raises(ValueError):
        panel.show_error(" ")
