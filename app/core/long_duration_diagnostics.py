"""Diagnostics for tracking long-duration application operation."""

from __future__ import annotations

import time


class LongDurationDiagnostics:
    def __init__(self):
        self.started_at = None
        self.finished_at = None
        self.cycles_completed = 0
        self.cycles_failed = 0
        self.errors = []

    def start(self, timestamp=None):
        self.started_at = time.monotonic() if timestamp is None else float(timestamp)
        self.finished_at = None
        self.cycles_completed = 0
        self.cycles_failed = 0
        self.errors.clear()
        return self.started_at

    def record_cycle(self, success=True, error=None):
        if success:
            self.cycles_completed += 1
        else:
            self.cycles_failed += 1
            if error is not None:
                self.errors.append(str(error))
        return {"success": bool(success), "error": str(error) if error is not None else None}

    def finish(self, timestamp=None):
        self.finished_at = time.monotonic() if timestamp is None else float(timestamp)
        if self.started_at is None:
            raise RuntimeError("diagnostic session has not been started")
        if self.finished_at < self.started_at:
            raise ValueError("finish timestamp cannot precede start timestamp")
        return self.summary()

    def summary(self, timestamp=None):
        end = self.finished_at
        if end is None and self.started_at is not None:
            end = time.monotonic() if timestamp is None else float(timestamp)
        duration = max(0.0, end - self.started_at) if self.started_at is not None and end is not None else 0.0
        total = self.cycles_completed + self.cycles_failed
        return {
            "started": self.started_at is not None,
            "finished": self.finished_at is not None,
            "duration_seconds": duration,
            "cycles_completed": self.cycles_completed,
            "cycles_failed": self.cycles_failed,
            "total_cycles": total,
            "success_rate": self.cycles_completed / total if total else 0.0,
            "errors": list(self.errors),
        }

    def reset(self):
        self.started_at = None
        self.finished_at = None
        self.cycles_completed = 0
        self.cycles_failed = 0
        self.errors.clear()


def create_long_duration_diagnostics():
    return LongDurationDiagnostics()
