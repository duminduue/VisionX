"""Finalization checklist for the VisionX multimodal interaction engine."""

from __future__ import annotations


class InteractionEngineFinalization:
    REQUIRED_CAPABILITIES = (
        "gesture_input_adapter",
        "eye_tracking_input_adapter",
        "voice_input_adapter",
        "facial_input_adapter",
        "input_priority",
        "conflict_resolution",
        "confidence_control",
        "mode_switching",
        "command_execution",
        "global_pause_resume",
        "emergency_stop",
        "error_recovery",
    )

    def __init__(self):
        self.capabilities = {}

    def record_capability(self, name, verified, notes=""):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("capability name must be a non-empty string")
        self.capabilities[name] = {"verified": bool(verified), "notes": str(notes)}
        return dict(self.capabilities[name])

    def missing_capabilities(self):
        return [name for name in self.REQUIRED_CAPABILITIES if name not in self.capabilities]

    def unverified_capabilities(self):
        return [name for name, item in self.capabilities.items() if not item["verified"]]

    def summary(self):
        missing = self.missing_capabilities()
        unverified = self.unverified_capabilities()
        verified_required = sum(
            name in self.capabilities and self.capabilities[name]["verified"]
            for name in self.REQUIRED_CAPABILITIES
        )
        return {
            "required_capabilities": len(self.REQUIRED_CAPABILITIES),
            "verified_required_capabilities": verified_required,
            "missing_capabilities": missing,
            "unverified_capabilities": unverified,
            "engine_finalized": not missing and not unverified,
        }

    def reset(self):
        self.capabilities.clear()


def create_interaction_engine_finalization():
    return InteractionEngineFinalization()
