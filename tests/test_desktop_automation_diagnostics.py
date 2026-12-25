"""Tests for desktop automation diagnostics without real desktop actions."""

import pytest
from app.core.desktop_automation_diagnostics import DesktopAutomationDiagnostics


def test_records_successful_simulated_action():
    result = DesktopAutomationDiagnostics().record_action("move_cursor", True)
    assert result["success"]
    assert result["simulated"]


def test_records_failure_and_error_text():
    result = DesktopAutomationDiagnostics().record_action("click", False, "blocked")
    assert not result["success"]
    assert result["error"] == "blocked"


def test_summary_counts_successes_and_failures():
    diagnostics = DesktopAutomationDiagnostics()
    diagnostics.record_action("move", True)
    diagnostics.record_action("click", False)
    summary = diagnostics.summary()
    assert summary["successful_actions"] == 1
    assert summary["failed_actions"] == 1


def test_success_rate_is_calculated():
    diagnostics = DesktopAutomationDiagnostics()
    diagnostics.record_action("move", True)
    diagnostics.record_action("click", True)
    diagnostics.record_action("type", False)
    assert diagnostics.summary()["success_rate"] == pytest.approx(2 / 3)


def test_real_action_can_be_marked_non_simulated():
    result = DesktopAutomationDiagnostics().record_action("open_app", True, simulated=False)
    assert not result["simulated"]


def test_empty_action_name_is_rejected():
    with pytest.raises(ValueError):
        DesktopAutomationDiagnostics().record_action(" ", True)


def test_empty_summary_has_zero_success_rate():
    assert DesktopAutomationDiagnostics().summary()["success_rate"] == 0.0


def test_reset_clears_action_history():
    diagnostics = DesktopAutomationDiagnostics()
    diagnostics.record_action("move", True)
    diagnostics.reset()
    assert diagnostics.summary()["total_actions"] == 0
