"""Tests for interaction engine finalization diagnostics."""

import pytest
from app.core.interaction_engine_finalization import InteractionEngineFinalization


def test_records_verified_capability():
    assert InteractionEngineFinalization().record_capability("input_priority", True)["verified"]


def test_rejects_blank_capability_name():
    with pytest.raises(ValueError):
        InteractionEngineFinalization().record_capability(" ", True)


def test_missing_capabilities_are_reported():
    assert "input_priority" in InteractionEngineFinalization().missing_capabilities()


def test_unverified_capability_is_reported():
    tracker = InteractionEngineFinalization()
    tracker.record_capability("input_priority", False)
    assert tracker.unverified_capabilities() == ["input_priority"]


def test_summary_counts_required_capabilities():
    tracker = InteractionEngineFinalization()
    tracker.record_capability("input_priority", True)
    summary = tracker.summary()
    assert summary["required_capabilities"] == len(tracker.REQUIRED_CAPABILITIES)
    assert summary["verified_required_capabilities"] == 1


def test_engine_finalized_when_all_capabilities_verified():
    tracker = InteractionEngineFinalization()
    for name in tracker.REQUIRED_CAPABILITIES:
        tracker.record_capability(name, True)
    assert tracker.summary()["engine_finalized"] is True


def test_missing_capability_prevents_finalization():
    tracker = InteractionEngineFinalization()
    for name in tracker.REQUIRED_CAPABILITIES[:-1]:
        tracker.record_capability(name, True)
    assert tracker.summary()["engine_finalized"] is False


def test_unverified_capability_prevents_finalization():
    tracker = InteractionEngineFinalization()
    for name in tracker.REQUIRED_CAPABILITIES:
        tracker.record_capability(name, name != "emergency_stop")
    assert tracker.summary()["engine_finalized"] is False


def test_notes_are_converted_to_text():
    tracker = InteractionEngineFinalization()
    tracker.record_capability("input_priority", True, notes=5)
    assert tracker.capabilities["input_priority"]["notes"] == "5"


def test_reset_clears_engine_review():
    tracker = InteractionEngineFinalization()
    tracker.record_capability("input_priority", True)
    tracker.reset()
    assert tracker.summary()["verified_required_capabilities"] == 0
