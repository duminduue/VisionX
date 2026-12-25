"""Diagnostics for unified multimodal interaction behavior."""

from __future__ import annotations


class UnifiedInteractionDiagnostics:
    def __init__(self):
        self.events = []

    def record_event(self, source, command, executed, expected_source=None):
        source = str(source).strip().lower()
        command = str(command).strip()
        executed = bool(executed)
        source_match = expected_source is None or source == str(expected_source).strip().lower()
        self.events.append({
            "source": source,
            "command": command,
            "executed": executed,
            "source_match": source_match,
        })
        return {"accepted": executed and source_match, "source_match": source_match}

    def summary(self):
        total = len(self.events)
        executed = sum(event["executed"] for event in self.events)
        source_matches = sum(event["source_match"] for event in self.events)
        return {
            "total_events": total,
            "executed_events": executed,
            "execution_rate": executed / total if total else 0.0,
            "source_match_rate": source_matches / total if total else 0.0,
        }

    def reset(self):
        self.events.clear()


def create_unified_interaction_diagnostics():
    return UnifiedInteractionDiagnostics()
