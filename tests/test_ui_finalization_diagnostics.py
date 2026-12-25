"""Tests for professional UI finalization diagnostics."""

import pytest
from app.ui.ui_finalization_diagnostics import UIFinalizationDiagnostics


def test_records_reviewed_ui_item():
    assert UIFinalizationDiagnostics().record_item("dashboard", True)["reviewed"]


def test_rejects_blank_item_name():
    with pytest.raises(ValueError):
        UIFinalizationDiagnostics().record_item(" ", True)


def test_missing_ui_items_are_listed():
    assert "dashboard" in UIFinalizationDiagnostics().missing_items()


def test_pending_review_item_is_listed():
    diagnostics = UIFinalizationDiagnostics()
    diagnostics.record_item("dashboard", False)
    assert diagnostics.pending_items() == ["dashboard"]


def test_summary_counts_required_items():
    diagnostics = UIFinalizationDiagnostics()
    diagnostics.record_item("dashboard", True)
    summary = diagnostics.summary()
    assert summary["required_items"] == len(diagnostics.REQUIRED_ITEMS)
    assert summary["reviewed_required_items"] == 1


def test_review_complete_when_all_required_items_reviewed():
    diagnostics = UIFinalizationDiagnostics()
    for name in diagnostics.REQUIRED_ITEMS:
        diagnostics.record_item(name, True)
    assert diagnostics.summary()["ui_review_complete"] is True


def test_missing_item_means_review_incomplete():
    diagnostics = UIFinalizationDiagnostics()
    for name in diagnostics.REQUIRED_ITEMS[:-1]:
        diagnostics.record_item(name, True)
    assert diagnostics.summary()["ui_review_complete"] is False


def test_unreviewed_item_means_review_incomplete():
    diagnostics = UIFinalizationDiagnostics()
    for name in diagnostics.REQUIRED_ITEMS:
        diagnostics.record_item(name, name != "dashboard")
    assert diagnostics.summary()["ui_review_complete"] is False


def test_notes_are_converted_to_text():
    diagnostics = UIFinalizationDiagnostics()
    diagnostics.record_item("dashboard", True, notes=42)
    assert diagnostics.items["dashboard"]["notes"] == "42"


def test_reset_clears_ui_review_data():
    diagnostics = UIFinalizationDiagnostics()
    diagnostics.record_item("dashboard", True)
    diagnostics.reset()
    assert diagnostics.summary()["reviewed_required_items"] == 0
