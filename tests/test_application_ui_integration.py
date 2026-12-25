"""Integration smoke tests for the VisionX desktop UI components."""

import pytest

pytest.importorskip("PySide6")
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget

from app.ui.main_window import create_main_window
from app.ui.dashboard import build_dashboard
from app.ui.webcam_preview import create_webcam_preview
from app.ui.hand_tracking_view import create_hand_tracking_view
from app.ui.eye_tracking_view import create_eye_tracking_view
from app.ui.facial_tracking_view import create_facial_tracking_view
from app.ui.voice_assistant_panel import create_voice_assistant_panel
from app.ui.tracking_status import create_tracking_status_panel
from app.ui.control_mode_selector import create_control_mode_selector
from app.ui.gesture_settings_panel import create_gesture_settings_panel
from app.ui.eye_calibration_panel import create_eye_calibration_panel
from app.ui.voice_settings_panel import create_voice_settings_panel
from app.ui.performance_monitor import PerformanceMonitor
from app.ui.application_settings import create_application_settings_panel
from app.ui.tracking_controls import create_tracking_controls
from app.ui.notification_system import create_notification_system
from app.ui.error_display import create_error_display


@pytest.fixture(scope="module")
def app():
    instance = QApplication.instance() or QApplication([])
    yield instance


def test_main_window_constructs(app):
    window = create_main_window()
    assert isinstance(window, QMainWindow)
    assert window.centralWidget() is not None


def test_dashboard_constructs(app):
    assert isinstance(build_dashboard(), QWidget)


@pytest.mark.parametrize("factory", [
    create_webcam_preview, create_hand_tracking_view, create_eye_tracking_view,
    create_facial_tracking_view, create_voice_assistant_panel,
    create_tracking_status_panel, create_control_mode_selector,
    create_gesture_settings_panel, create_eye_calibration_panel,
    create_voice_settings_panel, PerformanceMonitor,
    create_application_settings_panel, create_tracking_controls,
    create_notification_system, create_error_display,
])
def test_ui_component_constructs(app, factory):
    widget = factory()
    assert isinstance(widget, QWidget)


def test_basic_control_workflow(app):
    controls = create_tracking_controls()
    controls.start_tracking()
    assert controls.state == "running"
    controls.pause_tracking()
    assert controls.state == "paused"
    controls.resume_tracking()
    assert controls.state == "running"
    controls.stop_tracking()
    assert controls.state == "stopped"


def test_notification_and_error_panels_accept_messages(app):
    notifications = create_notification_system()
    notifications.show_notification("UI smoke test passed", level="success")
    assert "UI smoke test passed" in notifications.message_label.text()

    errors = create_error_display()
    errors.show_error("Sample test error", details="Smoke test details")
    assert "Sample test error" in errors.history.toPlainText()


def test_settings_panels_round_trip(app):
    app_settings = create_application_settings_panel()
    app_settings.set_settings({"theme": "Light", "camera_index": 1})
    assert app_settings.get_settings()["theme"] == "Light"

    voice_settings = create_voice_settings_panel()
    voice_settings.set_settings({"language": "Sinhala", "sensitivity": 80})
    assert voice_settings.get_settings()["language"] == "Sinhala"
