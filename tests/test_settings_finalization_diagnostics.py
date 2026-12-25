"""Tests for application settings finalization diagnostics."""

import pytest
from app.core.settings_finalization_diagnostics import SettingsFinalizationDiagnostics


def test_records_configured_setting():
    assert SettingsFinalizationDiagnostics().record_setting("theme", True)["configured"]


def test_rejects_blank_setting_name():
    with pytest.raises(ValueError):
        SettingsFinalizationDiagnostics().record_setting("", True)


def test_missing_settings_are_reported():
    assert "camera_index" in SettingsFinalizationDiagnostics().missing_settings()


def test_pending_setting_is_reported():
    diagnostics = SettingsFinalizationDiagnostics()
    diagnostics.record_setting("theme", False)
    assert diagnostics.pending_settings() == ["theme"]


def test_summary_counts_required_settings():
    diagnostics = SettingsFinalizationDiagnostics()
    diagnostics.record_setting("theme", True)
    summary = diagnostics.summary()
    assert summary["required_settings"] == len(diagnostics.REQUIRED_SETTINGS)
    assert summary["configured_required_settings"] == 1


def test_settings_finalized_when_all_required_are_configured():
    diagnostics = SettingsFinalizationDiagnostics()
    for name in diagnostics.REQUIRED_SETTINGS:
        diagnostics.record_setting(name, True)
    assert diagnostics.summary()["settings_finalized"] is True


def test_missing_setting_prevents_finalized_status():
    diagnostics = SettingsFinalizationDiagnostics()
    for name in diagnostics.REQUIRED_SETTINGS[:-1]:
        diagnostics.record_setting(name, True)
    assert diagnostics.summary()["settings_finalized"] is False


def test_unconfigured_setting_prevents_finalized_status():
    diagnostics = SettingsFinalizationDiagnostics()
    for name in diagnostics.REQUIRED_SETTINGS:
        diagnostics.record_setting(name, name != "theme")
    assert diagnostics.summary()["settings_finalized"] is False


def test_notes_are_converted_to_text():
    diagnostics = SettingsFinalizationDiagnostics()
    diagnostics.record_setting("theme", True, notes=17)
    assert diagnostics.settings["theme"]["notes"] == "17"


def test_reset_clears_settings_review():
    diagnostics = SettingsFinalizationDiagnostics()
    diagnostics.record_setting("theme", True)
    diagnostics.reset()
    assert diagnostics.summary()["configured_required_settings"] == 0
