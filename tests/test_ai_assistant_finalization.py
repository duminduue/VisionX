"""Tests for AI assistant integration finalization diagnostics."""

import pytest
from app.core.ai_assistant_finalization import AIAssistantFinalization


def test_records_reviewed_ai_item():
    assert AIAssistantFinalization().record_item("assistant_interface", True)["reviewed"]


def test_rejects_blank_item_name():
    with pytest.raises(ValueError):
        AIAssistantFinalization().record_item("", True)


def test_missing_items_are_reported():
    assert "assistant_interface" in AIAssistantFinalization().missing_items()


def test_pending_items_are_reported():
    tracker = AIAssistantFinalization()
    tracker.record_item("assistant_interface", False)
    assert tracker.pending_items() == ["assistant_interface"]


def test_summary_counts_required_items():
    tracker = AIAssistantFinalization()
    tracker.record_item("assistant_interface", True)
    summary = tracker.summary()
    assert summary["required_items"] == len(tracker.REQUIRED_ITEMS)
    assert summary["reviewed_required_items"] == 1


def test_assistant_finalized_when_all_items_reviewed():
    tracker = AIAssistantFinalization()
    for name in tracker.REQUIRED_ITEMS:
        tracker.record_item(name, True)
    assert tracker.summary()["ai_assistant_finalized"] is True


def test_missing_item_prevents_finalization():
    tracker = AIAssistantFinalization()
    for name in tracker.REQUIRED_ITEMS[:-1]:
        tracker.record_item(name, True)
    assert tracker.summary()["ai_assistant_finalized"] is False


def test_pending_item_prevents_finalization():
    tracker = AIAssistantFinalization()
    for name in tracker.REQUIRED_ITEMS:
        tracker.record_item(name, name != "offline_behavior")
    assert tracker.summary()["ai_assistant_finalized"] is False


def test_notes_are_converted_to_text():
    tracker = AIAssistantFinalization()
    tracker.record_item("assistant_interface", True, notes=8)
    assert tracker.items["assistant_interface"]["notes"] == "8"


def test_reset_clears_review_state():
    tracker = AIAssistantFinalization()
    tracker.record_item("assistant_interface", True)
    tracker.reset()
    assert tracker.summary()["reviewed_required_items"] == 0
