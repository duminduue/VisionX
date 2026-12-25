"""Tests for VisionX control mode selector."""

import pytest

pytest.importorskip("PySide6")
from PySide6.QtWidgets import QApplication, QWidget, QComboBox

from app.ui.control_mode_selector import create_control_mode_selector


@pytest.fixture(scope="module")
def app():
    instance = QApplication.instance() or QApplication([])
    yield instance


def test_returns_widget(app):
    assert isinstance(create_control_mode_selector(), QWidget)


def test_has_object_name(app):
    assert create_control_mode_selector().objectName() == "controlModeSelector"


def test_default_mode_gesture(app):
    assert create_control_mode_selector().selected_mode == "Gesture"


@pytest.mark.parametrize("mode", ["Gesture", "Eye Tracking", "Voice", "Facial Tracking", "Multimodal"])
def test_accepts_supported_initial_modes(app, mode):
    assert create_control_mode_selector(initial_mode=mode).selected_mode == mode


def test_has_combo_box(app):
    assert isinstance(create_control_mode_selector().combo, QComboBox)


def test_combo_contains_all_modes(app):
    selector = create_control_mode_selector()
    assert [selector.combo.itemText(i) for i in range(selector.combo.count())] == list(selector.MODES)


def test_set_mode_changes_selection(app):
    selector = create_control_mode_selector()
    selector.set_mode("Voice")
    assert selector.selected_mode == "Voice"


def test_rejects_unknown_initial_mode(app):
    with pytest.raises(ValueError):
        create_control_mode_selector(initial_mode="Unknown")


def test_rejects_unknown_mode_update(app):
    with pytest.raises(ValueError):
        create_control_mode_selector().set_mode("Unknown")
