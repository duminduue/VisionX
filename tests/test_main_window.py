"""Tests for VisionX main window construction."""

import pytest

pytest.importorskip("PySide6")
from PySide6.QtWidgets import QApplication, QMainWindow

from app.ui.main_window import create_main_window
from app.ui.ui_config import UIConfig


@pytest.fixture(scope="module")
def app():
    instance = QApplication.instance() or QApplication([])
    yield instance


def test_creates_main_window(app):
    window = create_main_window()
    assert isinstance(window, QMainWindow)


def test_window_title_contains_app_name(app):
    window = create_main_window(UIConfig(app_name="VisionX QA"))
    assert "VisionX QA" in window.windowTitle()


def test_window_uses_configured_dimensions(app):
    config = UIConfig(default_width=1440, default_height=900, minimum_width=960, minimum_height=640)
    window = create_main_window(config)
    assert window.width() == 1440
    assert window.height() == 900


def test_window_has_central_widget(app):
    window = create_main_window()
    assert window.centralWidget() is not None


def test_window_has_brand_heading(app):
    window = create_main_window()
    heading = window.findChild(object, "visionxHeading")
    assert heading is not None


def test_window_respects_minimum_size(app):
    config = UIConfig(minimum_width=1000, minimum_height=700)
    window = create_main_window(config)
    assert window.minimumWidth() == 1000
    assert window.minimumHeight() == 700
