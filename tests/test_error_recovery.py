"""Tests for VisionX intelligent error recovery."""

import pytest
from app.ai.error_recovery import IntelligentErrorRecovery


def test_low_confidence_requests_confirmation():
    assert IntelligentErrorRecovery().recover("low_confidence") == "ask_for_confirmation"


def test_unknown_command_shows_suggestions():
    assert IntelligentErrorRecovery().recover("command_not_understood") == "show_command_suggestions"


def test_tracking_lost_pauses_and_retries():
    assert IntelligentErrorRecovery().recover("tracking_lost") == "pause_and_retry_tracking"


def test_unavailable_device_switches_input():
    assert IntelligentErrorRecovery().recover("device_unavailable") == "switch_to_available_input"


def test_execution_failure_retries_once():
    recovery = IntelligentErrorRecovery()
    assert recovery.recover("execution_failed", "op1") == "retry"
    assert recovery.recover("execution_failed", "op1") == "report_error"


def test_retry_counts_are_isolated_by_operation():
    recovery = IntelligentErrorRecovery()
    assert recovery.recover("execution_failed", "op1") == "retry"
    assert recovery.recover("execution_failed", "op2") == "retry"


def test_reset_operation_allows_retry_again():
    recovery = IntelligentErrorRecovery()
    recovery.recover("execution_failed", "op1")
    recovery.reset_operation("op1")
    assert recovery.recover("execution_failed", "op1") == "retry"


def test_unknown_error_uses_safe_fallback():
    assert IntelligentErrorRecovery().recover("some_new_error") == "report_error_and_wait"


def test_rejects_negative_retry_limit():
    with pytest.raises(ValueError):
        IntelligentErrorRecovery(max_retries=-1)


def test_custom_retry_limit_is_respected():
    recovery = IntelligentErrorRecovery(max_retries=2)
    assert recovery.recover("execution_failed", "op") == "retry"
    assert recovery.recover("execution_failed", "op") == "retry"
    assert recovery.recover("execution_failed", "op") == "report_error"
