"""Tests for VisionX application release readiness."""

import pytest
from app.core.release_readiness import ReleaseReadiness


def test_records_component_finalization():
    tracker = ReleaseReadiness()
    assert tracker.record_component("desktop_ui", True)["finalized"]


def test_rejects_blank_component_name():
    with pytest.raises(ValueError):
        ReleaseReadiness().record_component("", True)


def test_missing_components_are_reported():
    assert "desktop_ui" in ReleaseReadiness().missing_components()


def test_pending_component_is_reported():
    tracker = ReleaseReadiness()
    tracker.record_component("desktop_ui", False)
    assert tracker.pending_components() == ["desktop_ui"]


def test_summary_counts_required_components():
    tracker = ReleaseReadiness()
    tracker.record_component("desktop_ui", True)
    summary = tracker.summary()
    assert summary["required_components"] == len(tracker.REQUIRED_COMPONENTS)
    assert summary["finalized_required_components"] == 1


def test_ready_requires_all_required_components():
    tracker = ReleaseReadiness()
    for name in tracker.REQUIRED_COMPONENTS:
        tracker.record_component(name, True)
    assert tracker.summary()["application_finalization_ready"] is True


def test_missing_component_prevents_ready_status():
    tracker = ReleaseReadiness()
    for name in tracker.REQUIRED_COMPONENTS[:-1]:
        tracker.record_component(name, True)
    assert tracker.summary()["application_finalization_ready"] is False


def test_unfinalized_required_component_prevents_ready_status():
    tracker = ReleaseReadiness()
    for name in tracker.REQUIRED_COMPONENTS:
        tracker.record_component(name, name != "ai_assistant")
    assert tracker.summary()["application_finalization_ready"] is False


def test_notes_are_stored_as_text():
    tracker = ReleaseReadiness()
    tracker.record_component("desktop_ui", True, notes=123)
    assert tracker.components["desktop_ui"]["notes"] == "123"


def test_reset_clears_readiness_state():
    tracker = ReleaseReadiness()
    tracker.record_component("desktop_ui", True)
    tracker.reset()
    assert tracker.summary()["finalized_required_components"] == 0
