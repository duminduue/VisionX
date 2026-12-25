"""Tests for Phase 07 desktop UI configuration."""

import pytest

from app.ui.ui_config import UIConfig


def test_default_ui_config():
    config = UIConfig()
    assert config.app_name == "VisionX"
    assert config.default_width == 1280
    assert config.default_height == 800
    assert config.theme == "dark"


def test_custom_ui_config():
    config = UIConfig(app_name="VisionX Test", default_width=1440, default_height=900)
    assert config.app_name == "VisionX Test"
    assert config.default_width == 1440


def test_rejects_empty_app_name():
    with pytest.raises(ValueError):
        UIConfig(app_name=" ")


def test_rejects_default_size_below_minimum():
    with pytest.raises(ValueError):
        UIConfig(default_width=800)


def test_rejects_nonpositive_minimum_size():
    with pytest.raises(ValueError):
        UIConfig(minimum_width=0)


@pytest.mark.parametrize("theme", ["dark", "light", "system"])
def test_accepts_supported_themes(theme):
    assert UIConfig(theme=theme).theme == theme


def test_rejects_unknown_theme():
    with pytest.raises(ValueError):
        UIConfig(theme="neon")
