"""Tests for VisionX voice settings panel."""

import pytest

pytest.importorskip("PySide6")
from PySide6.QtWidgets import QApplication, QWidget, QComboBox, QLineEdit, QCheckBox, QSlider

from app.ui.voice_settings_panel import create_voice_settings_panel


@pytest.fixture(scope="module")
def app():
    instance = QApplication.instance() or QApplication([])
    yield instance


def test_returns_widget(app):
    assert isinstance(create_voice_settings_panel(), QWidget)


def test_has_object_name(app):
    assert create_voice_settings_panel().objectName() == "voiceSettingsPanel"


def test_default_settings(app):
    panel = create_voice_settings_panel()
    assert panel.get_settings() == {"language": "English", "activation_phrase": "Hey VisionX", "tts_enabled": True, "sensitivity": 70}


def test_language_options(app):
    panel = create_voice_settings_panel()
    assert isinstance(panel.language_combo, QComboBox)
    assert [panel.language_combo.itemText(i) for i in range(panel.language_combo.count())] == ["English", "Sinhala"]


def test_activation_phrase_input(app):
    assert isinstance(create_voice_settings_panel().activation_phrase, QLineEdit)


def test_tts_checkbox_default_enabled(app):
    panel = create_voice_settings_panel()
    assert isinstance(panel.tts_enabled, QCheckBox)
    assert panel.tts_enabled.isChecked()


def test_sensitivity_slider_range(app):
    slider = create_voice_settings_panel().sensitivity
    assert isinstance(slider, QSlider)
    assert (slider.minimum(), slider.maximum()) == (1, 100)


def test_set_settings_updates_controls(app):
    panel = create_voice_settings_panel()
    panel.set_settings({"language": "Sinhala", "activation_phrase": "Hello Dumy", "tts_enabled": False, "sensitivity": 85})
    assert panel.get_settings() == {"language": "Sinhala", "activation_phrase": "Hello Dumy", "tts_enabled": False, "sensitivity": 85}


def test_rejects_unknown_language(app):
    with pytest.raises(ValueError):
        create_voice_settings_panel().set_settings({"language": "French"})


def test_rejects_empty_activation_phrase(app):
    with pytest.raises(ValueError):
        create_voice_settings_panel().set_settings({"activation_phrase": " "})


def test_rejects_invalid_sensitivity(app):
    with pytest.raises(ValueError):
        create_voice_settings_panel().set_settings({"sensitivity": 0})
