"""Tests for VisionX Windows installer specification."""

import pytest
from app.core.windows_installer_spec import WindowsInstallerSpec


def test_default_installer_spec_is_valid():
    assert WindowsInstallerSpec().validate()["valid"] is True


def test_installer_identifies_visionx_v5():
    spec = WindowsInstallerSpec()
    assert spec.values["version"] == "5.0.0"
    assert spec.values["executable_name"] == "VisionX.exe"


def test_required_fields_are_defined():
    assert len(WindowsInstallerSpec.REQUIRED_FIELDS) == 9


def test_missing_publisher_is_reported():
    spec = WindowsInstallerSpec({"publisher": ""})
    assert "publisher" in spec.validate()["missing_fields"]


def test_missing_license_is_reported():
    spec = WindowsInstallerSpec({"license_file": None})
    assert "license_file" in spec.validate()["missing_fields"]


def test_shortcut_options_default_to_boolean():
    spec = WindowsInstallerSpec()
    assert isinstance(spec.values["start_menu_shortcut"], bool)
    assert isinstance(spec.values["desktop_shortcut"], bool)


def test_uninstaller_is_enabled_by_default():
    assert WindowsInstallerSpec().values["uninstaller"] is True


def test_non_boolean_shortcut_option_is_invalid():
    spec = WindowsInstallerSpec({"desktop_shortcut": "yes"})
    assert spec.validate()["valid"] is False


def test_accepts_valid_installer_overrides():
    spec = WindowsInstallerSpec({"publisher": "Dumy"})
    assert spec.validate()["valid"] is True
    assert spec.values["publisher"] == "Dumy"


def test_exports_copy_of_installer_settings():
    spec = WindowsInstallerSpec()
    exported = spec.as_dict()
    exported["version"] = "changed"
    assert spec.values["version"] == "5.0.0"


def test_reports_multiple_missing_fields():
    spec = WindowsInstallerSpec({
        "publisher": "",
        "executable_name": "",
        "license_file": "",
    })
    assert len(spec.validate()["missing_fields"]) == 3
