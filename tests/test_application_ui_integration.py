"""Integration smoke tests for the VisionX desktop UI components."""

import pytest

pytest.importorskip("PySide6")
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget

from app.ui.main_window import create_main_window
from app.ui.dashboard import build_dashboard
from app.ui.webcam_preview import WebcamPreview
from app.ui.hand_tracking_view import HandTrackingView
from app.ui.eye_tracking_view import EyeTrackingView
from app.ui.facial_tracking_view import FacialTrackingView
from app.ui.voice_assistant_panel import VoiceAssistantPanel
from app.ui.tracking_status import TrackingStatus
from app.ui.control_mode_selector import ControlModeSelector
from app.ui.gesture_settings_panel import GestureSettingsPanel
from app.ui.eye_calibration_panel import EyeCalibrationPanel
from app.ui.voice_settings_panel import VoiceSettingsPanel
from app.ui.performance_monitor import PerformanceMonitor
from app.ui.application_settings import ApplicationSettingsPanel
from app.ui.tracking_controls import TrackingControls
from app.ui.notification_system import NotificationSystem
from app.ui.error_display import ErrorDisplay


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


@pytest.mark.parametrize("widget_type", [
    WebcamPreview, HandTrackingView, EyeTrackingView, FacialTrackingView,
    VoiceAssistantPanel, TrackingStatus, ControlModeSelector,
    GestureSettingsPanel, EyeCalibrationPanel, VoiceSettingsPanel,
    PerformanceMonitor, ApplicationSettingsPanel, TrackingControls,
    NotificationSystem, ErrorDisplay,
])
def test_ui_component_constructs(app, widget_type):
    widget = widget_type()
    assert isinstance(widget, QWidget)


def test_basic_control_workflow(app):
    controls = TrackingControls()
    controls.start_tracking()
    assert controls.state == "running"
    controls.pause_tracking()
    assert controls.state == "paused"
    controls.resume_tracking()
    assert controls.state == "running"
    controls.stop_tracking()
    assert controls.state == "stopped"


def test_notification_and_error_panels_accept_messages(app):
    notifications = NotificationSystem()
    notifications.show_notification("UI smoke test passed", level="success")
    assert "UI smoke test passed" in notifications.message_label.text()

    errors = ErrorDisplay()
    errors.show_error("Sample test error", details="Smoke test details")
    assert "Sample test error" in errors.history.toPlainText()


def test_settings_panels_round_trip(app):
    app_settings = ApplicationSettingsPanel()
    app_settings.set_settings({"theme": "Light", "camera_index": 1})
    assert app_settings.get_settings()["theme"] == "Light"

    voice_settings = VoiceSettingsPanel()
    voice_settings.set_settings({"language": "Sinhala", "sensitivity": 80})
    assert voice_settings.get_settings()["language"] == "Sinhala"
