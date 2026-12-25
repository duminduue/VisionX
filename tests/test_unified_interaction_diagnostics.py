"""Tests for unified interaction diagnostics."""

import pytest
from app.core.unified_interaction_diagnostics import UnifiedInteractionDiagnostics


def test_records_successful_interaction_event():
    result = UnifiedInteractionDiagnostics().record_event("gesture", "click", True)
    assert result["accepted"]


def test_expected_source_mismatch_is_not_accepted():
    result = UnifiedInteractionDiagnostics().record_event(
        "voice", "pause", True, expected_source="gesture"
    )
    assert not result["accepted"]
    assert not result["source_match"]


def test_execution_rate_counts_executed_events():
    diagnostics = UnifiedInteractionDiagnostics()
    diagnostics.record_event("gesture", "click", True)
    diagnostics.record_event("voice", "pause", False)
    assert diagnostics.summary()["execution_rate"] == pytest.approx(0.5)


def test_source_match_rate_is_reported():
    diagnostics = UnifiedInteractionDiagnostics()
    diagnostics.record_event("gesture", "click", True, "gesture")
    diagnostics.record_event("voice", "pause", True, "gesture")
    assert diagnostics.summary()["source_match_rate"] == pytest.approx(0.5)


def test_event_source_is_normalized():
    result = UnifiedInteractionDiagnostics().record_event(" GESTURE ", "click", True, "gesture")
    assert result["source_match"]


def test_empty_summary_has_zero_rates():
    summary = UnifiedInteractionDiagnostics().summary()
    assert summary["execution_rate"] == 0.0
    assert summary["source_match_rate"] == 0.0


def test_reset_clears_events():
    diagnostics = UnifiedInteractionDiagnostics()
    diagnostics.record_event("gesture", "click", True)
    diagnostics.reset()
    assert diagnostics.summary()["total_events"] == 0


def test_factory_returns_diagnostics_instance():
    from app.core.unified_interaction_diagnostics import create_unified_interaction_diagnostics
    assert isinstance(create_unified_interaction_diagnostics(), UnifiedInteractionDiagnostics)
