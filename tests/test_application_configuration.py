"""Tests for VisionX release application configuration."""

import pytest
from app.core.application_configuration import ApplicationConfiguration


def test_default_configuration_is_valid():
    assert ApplicationConfiguration().validate()["valid"] is True


def test_defaults_identify_visionx_v5():
    config = ApplicationConfiguration()
    assert config.get("app_name") == "VisionX"
    assert config.get("version") == "5.0.0"


def test_safe_mode_defaults_to_enabled():
    assert ApplicationConfiguration().get("safe_mode") is True


def test_tracking_does_not_auto_start_by_default():
    assert ApplicationConfiguration().get("auto_start_tracking") is False


def test_external_ai_is_disabled_by_default():
    assert ApplicationConfiguration().get("allow_external_ai") is False


def test_accepts_valid_overrides():
    config = ApplicationConfiguration({"log_level": "DEBUG"})
    assert config.get("log_level") == "DEBUG"
    assert config.validate()["valid"] is True


def test_rejects_unsupported_startup_mode():
    config = ApplicationConfiguration({"startup_mode": "unknown"})
    assert "startup_mode is unsupported" in config.validate()["errors"]


def test_rejects_unsupported_log_level():
    config = ApplicationConfiguration({"log_level": "TRACE"})
    assert "log_level is unsupported" in config.validate()["errors"]


def test_rejects_non_boolean_safety_setting():
    config = ApplicationConfiguration({"safe_mode": "yes"})
    assert config.validate()["valid"] is False


def test_set_and_export_configuration():
    config = ApplicationConfiguration()
    config.set("theme", "dark")
    assert config.as_dict()["theme"] == "dark"


def test_rejects_blank_configuration_key():
    with pytest.raises(ValueError):
        ApplicationConfiguration().set(" ", 1)


def test_reports_multiple_invalid_values():
    config = ApplicationConfiguration({
        "app_name": "",
        "version": "",
        "startup_mode": "invalid",
        "log_level": "invalid",
    })
    assert len(config.validate()["errors"]) >= 4
