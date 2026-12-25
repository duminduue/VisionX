"""Tests for VisionX notification system."""

import pytest

pytest.importorskip("PySide6")
from PySide6.QtWidgets import QApplication, QWidget

from app.ui.notification_system import create_notification_system


@pytest.fixture(scope="module")
def app():
    instance = QApplication.instance() or QApplication([])
    yield instance


def test_returns_widget(app):
    assert isinstance(create_notification_system(), QWidget)


def test_object_name(app):
    assert create_notification_system().objectName() == "notificationSystem"


def test_initial_state(app):
    panel = create_notification_system()
    assert panel.message_label.text() == "No notifications"
    assert not panel.clear_button.isEnabled()


def test_shows_info_notification(app):
    panel = create_notification_system()
    panel.show_notification("Camera connected")
    assert panel.message_label.text() == "INFO: Camera connected"
    assert panel.clear_button.isEnabled()


def test_shows_notification_level(app):
    panel = create_notification_system()
    panel.show_notification("Tracking active", level="success")
    assert panel.message_label.text() == "SUCCESS: Tracking active"


def test_clear_notification(app):
    panel = create_notification_system()
    panel.show_notification("Warning message", level="warning")
    panel.clear_button.click()
    assert panel.message_label.text() == "No notifications"
    assert not panel.clear_button.isEnabled()


def test_rejects_empty_message(app):
    panel = create_notification_system()
    with pytest.raises(ValueError):
        panel.show_notification(" ")


def test_rejects_invalid_level(app):
    panel = create_notification_system()
    with pytest.raises(ValueError):
        panel.show_notification("Hello", level="critical")
