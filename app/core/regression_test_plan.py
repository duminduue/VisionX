"""Final regression test plan tracking for VisionX V5.0."""

from __future__ import annotations


class RegressionTestPlan:
    REQUIRED_TESTS = (
        "core_unit_tests",
        "ui_component_tests",
        "webcam_diagnostics_tests",
        "gesture_pipeline_tests",
        "virtual_mouse_tests",
        "eye_tracking_tests",
        "voice_assistant_tests",
        "facial_tracking_tests",
        "unified_interaction_tests",
        "settings_tests",
        "ai_assistant_tests",
        "error_recovery_tests",
        "desktop_automation_safety_tests",
        "performance_diagnostics_tests",
        "long_duration_tests",
        "release_readiness_tests",
    )

    def __init__(self):
        self.results = {}

    def record_test(self, name, passed, details=""):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("test name must be a non-empty string")
        self.results[name] = {"passed": bool(passed), "details": str(details)}
        return dict(self.results[name])

    def missing_tests(self):
        return [name for name in self.REQUIRED_TESTS if name not in self.results]

    def failed_tests(self):
        return [name for name, result in self.results.items() if not result["passed"]]

    def summary(self):
        missing = self.missing_tests()
        failed = self.failed_tests()
        passed_required = sum(
            name in self.results and self.results[name]["passed"]
            for name in self.REQUIRED_TESTS
        )
        return {
            "required_tests": len(self.REQUIRED_TESTS),
            "passed_required_tests": passed_required,
            "missing_tests": missing,
            "failed_tests": failed,
            "regression_suite_complete": not missing and not failed,
        }

    def reset(self):
        self.results.clear()


def create_regression_test_plan():
    return RegressionTestPlan()
