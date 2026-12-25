"""Tests for VisionX dashboard layout."""

import pytest

pytest.importorskip("PySide6")
from PySide6.QtWidgets import QApplication, QWidget

from app.ui.dashboard import build_dashboard


@pytest.fixture(scope="module")
def app():
    instance = QApplication.instance() or QApplication([])
    yield instance


def test_build_dashboard_returns_widget(app):
    assert isinstance(build_dashboard(), QWidget)


def test_dashboard_has_expected_object_name(app):
    assert build_dashboard().objectName() == "visionxDashboard"


def test_dashboard_contains_title(app):
    dashboard = build_dashboard()
    labels = dashboard.findChildren(type(dashboard.layout().itemAt(0).widget()))
    assert any(label.text() == "Dashboard" for label in labels)


def test_dashboard_contains_summary_cards(app):
    dashboard = build_dashboard()
    for name in ("systemStatusCard", "activeModeCard", "cameraStatusCard", "assistantStatusCard"):
        assert dashboard.findChild(QWidget, name) is not None


def test_dashboard_contains_four_main_panels(app):
    dashboard = build_dashboard()
    panels = dashboard.findChildren(QWidget, "dashboardPanel")
    assert len(panels) == 4


def test_dashboard_has_live_vision_panel(app):
    dashboard = build_dashboard()
    assert any(w.text() == "Live Vision" for w in dashboard.findChildren(QWidget))


def test_dashboard_has_performance_panel(app):
    dashboard = build_dashboard()
    assert any(w.text() == "Performance" for w in dashboard.findChildren(QWidget))


def test_dashboard_has_voice_panel(app):
    dashboard = build_dashboard()
    assert any(w.text() == "Voice Assistant" for w in dashboard.findChildren(QWidget))
