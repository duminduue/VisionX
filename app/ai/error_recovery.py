"""Safe recovery strategies for VisionX intelligent interaction errors."""

from __future__ import annotations


class IntelligentErrorRecovery:
    RECOVERY_ACTIONS = {
        "low_confidence": "ask_for_confirmation",
        "command_not_understood": "show_command_suggestions",
        "tracking_lost": "pause_and_retry_tracking",
        "device_unavailable": "switch_to_available_input",
        "execution_failed": "retry_once_then_report",
        "unknown": "report_error_and_wait",
    }

    def __init__(self, max_retries=1):
        retries = int(max_retries)
        if retries < 0:
            raise ValueError("max_retries cannot be negative")
        self.max_retries = retries
        self._retry_counts: dict[str, int] = {}

    def recover(self, error_type, operation_id="default"):
        key = str(error_type).strip().lower()
        operation = str(operation_id).strip() or "default"
        action = self.RECOVERY_ACTIONS.get(key, self.RECOVERY_ACTIONS["unknown"])
        if key == "execution_failed":
            count = self._retry_counts.get(operation, 0)
            if count < self.max_retries:
                self._retry_counts[operation] = count + 1
                return "retry"
            return "report_error"
        if key == "tracking_lost":
            return "pause_and_retry_tracking"
        return action

    def reset_operation(self, operation_id="default"):
        self._retry_counts.pop(str(operation_id).strip() or "default", None)

    def retry_count(self, operation_id="default"):
        return self._retry_counts.get(str(operation_id).strip() or "default", 0)


def create_error_recovery(**kwargs):
    return IntelligentErrorRecovery(**kwargs)
