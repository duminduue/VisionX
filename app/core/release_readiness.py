"""Release-readiness checks for the VisionX V5.0 application."""

from __future__ import annotations


class ReleaseReadiness:
    REQUIRED_COMPONENTS = (
        "desktop_ui",
        "application_settings",
        "interaction_engine",
        "ai_assistant",
        "tracking_subsystems",
        "command_execution",
        "error_handling",
    )

    def __init__(self):
        self.components = {}

    def record_component(self, name, finalized, notes=""):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("component name must be a non-empty string")
        self.components[name] = {
            "finalized": bool(finalized),
            "notes": str(notes),
        }
        return dict(self.components[name])

    def missing_components(self):
        return [name for name in self.REQUIRED_COMPONENTS if name not in self.components]

    def pending_components(self):
        return [
            name for name, result in self.components.items()
            if not result["finalized"]
        ]

    def summary(self):
        missing = self.missing_components()
        pending = self.pending_components()
        finalized_required = sum(
            name in self.components and self.components[name]["finalized"]
            for name in self.REQUIRED_COMPONENTS
        )
        return {
            "required_components": len(self.REQUIRED_COMPONENTS),
            "finalized_required_components": finalized_required,
            "missing_components": missing,
            "pending_components": pending,
            "application_finalization_ready": not missing and not pending,
        }

    def reset(self):
        self.components.clear()


def create_release_readiness():
    return ReleaseReadiness()
