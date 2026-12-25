"""Tests for VisionX standalone build specification."""

import pytest
from app.core.standalone_build_spec import StandaloneBuildSpec


def test_default_build_spec_is_valid():
    assert StandaloneBuildSpec().validate()["valid"] is True


def test_build_targets_windows_x64():
    assert StandaloneBuildSpec().values["target_platform"] == "windows-x64"


def test_build_uses_visionx_executable_name():
    assert StandaloneBuildSpec().values["executable_name"] == "VisionX.exe"


def test_one_file_bundle_enabled_by_default():
    assert StandaloneBuildSpec().values["one_file_bundle"] is True


def test_assets_are_included_by_default():
    assert StandaloneBuildSpec().values["include_assets"] is True


def test_secrets_excluded_by_default():
    assert StandaloneBuildSpec().values["exclude_secrets"] is True


def test_rejects_build_that_includes_secrets():
    spec = StandaloneBuildSpec({"exclude_secrets": False})
    assert spec.validate()["valid"] is False


def test_rejects_unsupported_platform():
    spec = StandaloneBuildSpec({"target_platform": "linux"})
    assert spec.validate()["valid"] is False


def test_rejects_non_boolean_bundle_option():
    spec = StandaloneBuildSpec({"one_file_bundle": "yes"})
    assert spec.validate()["valid"] is False


def test_reports_missing_entry_point():
    spec = StandaloneBuildSpec({"application_entry_point": ""})
    assert "application_entry_point" in spec.validate()["missing_fields"]


def test_exports_copy_of_build_settings():
    spec = StandaloneBuildSpec()
    exported = spec.as_dict()
    exported["version"] = "changed"
    assert spec.values["version"] == "5.0.0"
