"""Tests for hand tracking visualization panel."""

import pytest

pytest.importorskip("PySide6")
from PySide6.QtWidgets import QApplication, QWidget, QLabel, QProgressBar

from app.ui.hand_tracking_view import create_hand_tracking_view


@pytest.fixture(scope="module")
def app():
    instance = QApplication.instance() or QApplication([])
    yield instance


def test_returns_widget(app):
    assert isinstance(create_hand_tracking_view(), QWidget)


def test_has_object_name(app):
    assert create_hand_tracking_view().objectName() == "handTrackingView"


def test_initial_status_is_inactive(app):
    view = create_hand_tracking_view()
    assert view.status_label.text() == "Hand tracking: inactive"


def test_initial_landmark_count_is_zero(app):
    view = create_hand_tracking_view()
    assert view.landmark_label.text() == "Detected landmarks: 0"


def test_has_confidence_bar(app):
    assert isinstance(create_hand_tracking_view().confidence_bar, QProgressBar)


def test_updates_active_status_and_count(app):
    view = create_hand_tracking_view()
    view.update_tracking(True, 21, 0.87)
    assert view.status_label.text() == "Hand tracking: active"
    assert view.landmark_label.text() == "Detected landmarks: 21"
    assert view.confidence_bar.value() == 87


def test_updates_inactive_state(app):
    view = create_hand_tracking_view()
    view.update_tracking(False, 0, 0.0)
    assert view.status_label.text() == "Hand tracking: inactive"
    assert view.confidence_bar.value() == 0


def test_rejects_negative_landmark_count(app):
    with pytest.raises(ValueError):
        create_hand_tracking_view().update_tracking(True, -1, 0.5)


def test_rejects_confidence_out_of_range(app):
    with pytest.raises(ValueError):
        create_hand_tracking_view().update_tracking(True, 1, 1.5)
