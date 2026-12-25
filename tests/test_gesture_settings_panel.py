"""Tests for VisionX gesture settings panel."""

import pytest

pytest.importorskip("PySide6")
from PySide6.QtWidgets import QApplication, QWidget, QSlider, QCheckBox

from app.ui.gesture_settings_panel import create_gesture_settings_panel


@pytest.fixture(scope="module")
def app():
    instance = QApplication.instance() or QApplication([])
    yield instance


def test_returns_widget(app):
    assert isinstance(create_gesture_settings_panel(), QWidget)


def test_has_object_name(app):
    assert create_gesture_settings_panel().objectName() == "gestureSettingsPanel"


def test_default_settings(app):
    panel = create_gesture_settings_panel()
    assert panel.get_settings() == {"sensitivity": 50, "smoothing": 5, "click_debounce": True}


def test_sensitivity_slider_range(app):
    slider = create_gesture_settings_panel().sensitivity_slider
    assert isinstance(slider, QSlider)
    assert (slider.minimum(), slider.maximum()) == (1, 100)


def test_smoothing_slider_range(app):
    slider = create_gesture_settings_panel().smoothing_slider
    assert isinstance(slider, QSlider)
    assert (slider.minimum(), slider.maximum()) == (0, 20)


def test_click_debounce_checkbox(app):
    panel = create_gesture_settings_panel()
    assert isinstance(panel.click_debounce, QCheckBox)
    assert panel.click_debounce.isChecked()


def test_slider_updates_label(app):
    panel = create_gesture_settings_panel()
    panel.sensitivity_slider.setValue(72)
    panel.smoothing_slider.setValue(8)
    assert panel.sensitivity_label.text() == "Cursor sensitivity: 72"
    assert panel.smoothing_label.text() == "Cursor smoothing: 8"


def test_set_settings_updates_controls(app):
    panel = create_gesture_settings_panel()
    panel.set_settings({"sensitivity": 80, "smoothing": 12, "click_debounce": False})
    assert panel.get_settings() == {"sensitivity": 80, "smoothing": 12, "click_debounce": False}


def test_rejects_invalid_sensitivity(app):
    with pytest.raises(ValueError):
        create_gesture_settings_panel().set_settings({"sensitivity": 0})


def test_rejects_invalid_smoothing(app):
    with pytest.raises(ValueError):
        create_gesture_settings_panel().set_settings({"smoothing": 21})
