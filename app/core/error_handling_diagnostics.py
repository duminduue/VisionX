"""Diagnostics for application error handling and recovery outcomes."""

from __future__ import annotations


class ErrorHandlingDiagnostics:
    def __init__(self):
        self.records = []

    def record_error(self, category, message, recovered=False, recovery_action=None):
        category = str(category).strip()
        message = str(message).strip()
        if not category or not message:
            raise ValueError("error category and message are required")
        record = {
            "category": category,
            "message": message,
            "recovered": bool(recovered),
            "recovery_action": str(recovery_action) if recovery_action is not None else None,
        }
        self.records.append(record)
        return record.copy()

    def summary(self):
        total = len(self.records)
        recovered = sum(record["recovered"] for record in self.records)
        categories = sorted({record["category"] for record in self.records})
        return {
            "total_errors": total,
            "recovered_errors": recovered,
            "unrecovered_errors": total - recovered,
            "recovery_rate": recovered / total if total else 0.0,
            "categories": categories,
        }

    def reset(self):
        self.records.clear()


def create_error_handling_diagnostics():
    return ErrorHandlingDiagnostics()
