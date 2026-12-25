"""Tests for eye tracking visualization panel."""

import pytest

pytest.importorskip("PySide6")
from PySide6.QtWidgets import QApplication, QWidget, QProgressBar

from app.ui.eye_tracking_view import create_eye_tracking_view


@pytest.fixture(scope="module")
def app():
    instance = QApplication.instance() or QApplication([])
    yield instance


def test_returns_widget(app):
    assert isinstance(create_eye_tracking_view(), QWidget)


def test_has_object_name(app):
    assert create_eye_tracking_view().objectName() == "eyeTrackingView"


def test_initial_status_inactive(app):
    assert create_eye_tracking_view().status_label.text() == "Eye tracking: inactive"


def test_initial_gaze_position_placeholder(app):
    assert create_eye_tracking_view().gaze_label.text() == "Gaze position: —"


def test_has_confidence_bar(app):
    assert isinstance(create_eye_tracking_view().confidence_bar, QProgressBar)


def test_updates_gaze_and_confidence(app):
    view = create_eye_tracking_view()
    view.update_tracking(True, 640, 360, 0.92)
    assert view.status_label.text() == "Eye tracking: active"
    assert view.gaze_label.text() == "Gaze position: (640, 360)"
    assert view.confidence_bar.value() == 92


def test_updates_inactive_without_gaze(app):
    view = create_eye_tracking_view()
    view.update_tracking(False)
    assert view.status_label.text() == "Eye tracking: inactive"
    assert view.gaze_label.text() == "Gaze position: —"
    assert view.confidence_bar.value() == 0


def test_rejects_partial_gaze_coordinates(app):
    with pytest.raises(ValueError):
        create_eye_tracking_view().update_tracking(True, 100, None, 0.5)


def test_rejects_invalid_confidence(app):
    with pytest.raises(ValueError):
        create_eye_tracking_view().update_tracking(True, 100, 200, -0.1)
