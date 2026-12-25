"""Tests for facial tracking visualization panel."""

import pytest

pytest.importorskip("PySide6")
from PySide6.QtWidgets import QApplication, QWidget, QProgressBar

from app.ui.facial_tracking_view import create_facial_tracking_view


@pytest.fixture(scope="module")
def app():
    instance = QApplication.instance() or QApplication([])
    yield instance


def test_returns_widget(app):
    assert isinstance(create_facial_tracking_view(), QWidget)


def test_has_object_name(app):
    assert create_facial_tracking_view().objectName() == "facialTrackingView"


def test_initial_status_inactive(app):
    assert create_facial_tracking_view().status_label.text() == "Facial tracking: inactive"


def test_initial_pose_placeholder(app):
    assert create_facial_tracking_view().pose_label.text() == "Head pose: —"


def test_has_confidence_bar(app):
    assert isinstance(create_facial_tracking_view().confidence_bar, QProgressBar)


def test_updates_pose_and_confidence(app):
    view = create_facial_tracking_view()
    view.update_tracking(True, yaw=5.2, pitch=-2.0, roll=1.5, confidence=0.91)
    assert view.status_label.text() == "Facial tracking: active"
    assert "yaw 5.2°" in view.pose_label.text()
    assert "pitch -2.0°" in view.pose_label.text()
    assert view.confidence_bar.value() == 91


def test_updates_inactive_without_pose(app):
    view = create_facial_tracking_view()
    view.update_tracking(False)
    assert view.status_label.text() == "Facial tracking: inactive"
    assert view.pose_label.text() == "Head pose: —"
    assert view.confidence_bar.value() == 0


def test_rejects_partial_pose_values(app):
    with pytest.raises(ValueError):
        create_facial_tracking_view().update_tracking(True, yaw=1.0, pitch=None, roll=0.0)


def test_rejects_invalid_confidence(app):
    with pytest.raises(ValueError):
        create_facial_tracking_view().update_tracking(True, confidence=1.2)
