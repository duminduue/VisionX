"""Tests for VisionX application settings panel."""

import pytest

pytest.importorskip("PySide6")
from PySide6.QtWidgets import QApplication, QWidget, QComboBox, QCheckBox, QSpinBox

from app.ui.application_settings import create_application_settings_panel


@pytest.fixture(scope="module")
def app():
    instance = QApplication.instance() or QApplication([])
    yield instance


def test_returns_widget(app):
    panel = create_application_settings_panel()
    assert isinstance(panel, QWidget)


def test_object_name(app):
    panel = create_application_settings_panel()
    assert panel.objectName() == "applicationSettingsPanel"


def test_default_settings(app):
    panel = create_application_settings_panel()
    assert panel.get_settings() == {
        "theme": "Dark", "start_with_windows": False,
        "show_notifications": True, "camera_index": 0,
    }


def test_theme_options(app):
    panel = create_application_settings_panel()
    assert isinstance(panel.theme_combo, QComboBox)
    assert [panel.theme_combo.itemText(i) for i in range(panel.theme_combo.count())] == ["Dark", "Light"]


def test_boolean_controls(app):
    panel = create_application_settings_panel()
    assert isinstance(panel.start_with_windows, QCheckBox)
    assert isinstance(panel.show_notifications, QCheckBox)


def test_camera_index_control(app):
    panel = create_application_settings_panel()
    assert isinstance(panel.camera_index, QSpinBox)
    assert (panel.camera_index.minimum(), panel.camera_index.maximum()) == (0, 10)


def test_set_settings(app):
    panel = create_application_settings_panel()
    panel.set_settings({"theme": "Light", "start_with_windows": True, "show_notifications": False, "camera_index": 2})
    assert panel.get_settings() == {
        "theme": "Light", "start_with_windows": True,
        "show_notifications": False, "camera_index": 2,
    }


def test_rejects_invalid_theme(app):
    panel = create_application_settings_panel()
    with pytest.raises(ValueError):
        panel.set_settings({"theme": "Blue"})


def test_rejects_camera_out_of_range(app):
    panel = create_application_settings_panel()
    with pytest.raises(ValueError):
        panel.set_settings({"camera_index": 11})


def test_reset_to_defaults(app):
    panel = create_application_settings_panel()
    panel.set_settings({"theme": "Light", "camera_index": 4})
    panel.reset_settings()
    assert panel.get_settings()["theme"] == "Dark"
    assert panel.get_settings()["camera_index"] == 0
