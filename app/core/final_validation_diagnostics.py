"""Final system validation report helpers for VisionX."""

from __future__ import annotations


class FinalValidationDiagnostics:
    REQUIRED_CHECKS = (
        "unit_tests",
        "integration_tests",
        "webcam",
        "hand_tracking",
        "gesture_recognition",
        "virtual_mouse",
        "eye_tracking",
        "gaze_calibration",
        "voice_recognition",
        "facial_movement",
        "unified_interaction",
        "desktop_automation",
        "error_handling",
        "application_stability",
        "interaction_latency",
        "fps_performance",
        "cpu_utilization",
        "ram_utilization",
        "image_processing",
        "model_inference",
        "application_responsiveness",
        "long_duration_operation",
    )

    def __init__(self):
        self.results = {}

    def record_check(self, name, passed, details=None):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("check name must be a non-empty string")
        self.results[name] = {
            "passed": bool(passed),
            "details": details,
        }
        return dict(self.results[name])

    def missing_checks(self):
        return [name for name in self.REQUIRED_CHECKS if name not in self.results]

    def failed_checks(self):
        return [name for name, result in self.results.items() if not result["passed"]]

    def summary(self):
        total = len(self.results)
        passed = sum(result["passed"] for result in self.results.values())
        missing = self.missing_checks()
        failed = self.failed_checks()
        return {
            "total_checks": total,
            "passed_checks": passed,
            "failed_checks": len(failed),
            "missing_checks": missing,
            "failed_check_names": failed,
            "completion_rate": passed / len(self.REQUIRED_CHECKS),
            "validation_complete": not missing and not failed,
        }

    def reset(self):
        self.results.clear()


def create_final_validation_diagnostics():
    return FinalValidationDiagnostics()
