"""Application settings finalization and validation checklist."""

from __future__ import annotations


class SettingsFinalizationDiagnostics:
    REQUIRED_SETTINGS = (
        "camera_index",
        "camera_resolution",
        "gesture_sensitivity",
        "eye_tracking_sensitivity",
        "voice_language",
        "voice_confidence_threshold",
        "interaction_mode",
        "startup_behavior",
        "pause_hotkey",
        "emergency_stop",
        "theme",
        "settings_persistence",
    )

    def __init__(self):
        self.settings = {}

    def record_setting(self, name, configured, notes=""):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("setting name must be a non-empty string")
        self.settings[name] = {"configured": bool(configured), "notes": str(notes)}
        return dict(self.settings[name])

    def missing_settings(self):
        return [name for name in self.REQUIRED_SETTINGS if name not in self.settings]

    def pending_settings(self):
        return [name for name, item in self.settings.items() if not item["configured"]]

    def summary(self):
        missing = self.missing_settings()
        pending = self.pending_settings()
        configured_required = sum(
            name in self.settings and self.settings[name]["configured"]
            for name in self.REQUIRED_SETTINGS
        )
        return {
            "required_settings": len(self.REQUIRED_SETTINGS),
            "configured_required_settings": configured_required,
            "missing_settings": missing,
            "pending_settings": pending,
            "settings_finalized": not missing and not pending,
        }

    def reset(self):
        self.settings.clear()


def create_settings_finalization_diagnostics():
    return SettingsFinalizationDiagnostics()
