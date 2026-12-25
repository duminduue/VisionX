"""Diagnostics for application stability over repeated runtime cycles."""

from __future__ import annotations


class ApplicationStabilityDiagnostics:
    def __init__(self):
        self.cycles = []

    def record_cycle(self, completed=True, exception=None, duration_seconds=0.0):
        duration = float(duration_seconds)
        if duration < 0:
            raise ValueError("duration must be nonnegative")
        record = {
            "completed": bool(completed) and exception is None,
            "exception": str(exception) if exception is not None else None,
            "duration_seconds": duration,
        }
        self.cycles.append(record)
        return record.copy()

    def summary(self):
        total = len(self.cycles)
        completed = sum(cycle["completed"] for cycle in self.cycles)
        durations = [cycle["duration_seconds"] for cycle in self.cycles]
        return {
            "total_cycles": total,
            "completed_cycles": completed,
            "failed_cycles": total - completed,
            "completion_rate": completed / total if total else 0.0,
            "total_runtime_seconds": sum(durations),
            "mean_cycle_seconds": sum(durations) / total if total else 0.0,
        }

    def reset(self):
        self.cycles.clear()


def create_application_stability_diagnostics():
    return ApplicationStabilityDiagnostics()
