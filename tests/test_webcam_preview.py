"""Tests for VisionX webcam preview widget."""

import numpy as np
import pytest

pytest.importorskip("PySide6")
from PySide6.QtWidgets import QApplication, QWidget, QLabel

from app.ui.webcam_preview import create_webcam_preview


@pytest.fixture(scope="module")
def app():
    instance = QApplication.instance() or QApplication([])
    yield instance


def test_preview_returns_widget(app):
    assert isinstance(create_webcam_preview(), QWidget)


def test_preview_has_object_name(app):
    assert create_webcam_preview().objectName() == "webcamPreview"


def test_preview_has_image_label(app):
    preview = create_webcam_preview()
    assert preview.findChild(QLabel, "webcamImage") is not None


def test_preview_starts_with_standby_message(app):
    preview = create_webcam_preview()
    assert preview.image_label.text() == "Camera preview — stopped"


def test_invalid_none_frame_returns_false(app):
    preview = create_webcam_preview()
    assert preview.show_frame(None) is False


def test_empty_frame_returns_false(app):
    preview = create_webcam_preview()
    assert preview.show_frame(np.array([])) is False


def test_invalid_frame_displays_error_message(app):
    preview = create_webcam_preview()
    assert preview.show_frame(np.array([1, 2, 3])) is False
    assert preview.image_label.text() == "Unable to display frame"


def test_show_message_updates_label(app):
    preview = create_webcam_preview()
    preview.show_message("Camera disconnected")
    assert preview.image_label.text() == "Camera disconnected"
