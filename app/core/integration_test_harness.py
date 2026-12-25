"""Hardware-free integration test framework helpers for VisionX."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class IntegrationResult:
    name: str
    passed: bool
    details: str = ""
    outputs: dict[str, Any] = field(default_factory=dict)


class IntegrationTestHarness:
    """Run named component checks and collect results without real hardware."""

    def __init__(self):
        self.results: list[IntegrationResult] = []

    def run_check(self, name, check, *args, **kwargs):
        label = str(name).strip()
        if not label:
            raise ValueError("check name cannot be empty")
        try:
            output = check(*args, **kwargs)
            result = IntegrationResult(label, True, "check completed", {"output": output})
        except Exception as exc:
            result = IntegrationResult(label, False, f"{type(exc).__name__}: {exc}")
        self.results.append(result)
        return result

    def summary(self):
        total = len(self.results)
        passed = sum(result.passed for result in self.results)
        failed = total - passed
        return {"total": total, "passed": passed, "failed": failed, "success": failed == 0}

    def reset(self):
        self.results.clear()


def create_integration_harness():
    return IntegrationTestHarness()
