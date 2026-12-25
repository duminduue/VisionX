"""Safe diagnostics for Windows desktop automation integration."""

from __future__ import annotations


class DesktopAutomationDiagnostics:
    def __init__(self):
        self.results = []

    def record_action(self, action, success, error=None, simulated=True):
        action = str(action).strip()
        if not action:
            raise ValueError("action name cannot be empty")
        result = {
            "action": action,
            "success": bool(success),
            "error": str(error) if error is not None else None,
            "simulated": bool(simulated),
        }
        self.results.append(result)
        return result.copy()

    def summary(self):
        total = len(self.results)
        successful = sum(result["success"] for result in self.results)
        failed = total - successful
        return {
            "total_actions": total,
            "successful_actions": successful,
            "failed_actions": failed,
            "success_rate": successful / total if total else 0.0,
            "simulated_actions": sum(result["simulated"] for result in self.results),
        }

    def reset(self):
        self.results.clear()


def create_desktop_automation_diagnostics():
    return DesktopAutomationDiagnostics()
