"""Professional desktop UI finalization checklist and diagnostics."""

from __future__ import annotations


class UIFinalizationDiagnostics:
    REQUIRED_ITEMS = (
        "main_window_layout",
        "dashboard",
        "webcam_preview",
        "tracking_panels",
        "voice_assistant_panel",
        "status_indicators",
        "mode_selector",
        "settings_dialog",
        "notifications",
        "error_feedback",
        "keyboard_accessibility",
        "window_resize_behavior",
    )

    def __init__(self):
        self.items = {}

    def record_item(self, name, reviewed, notes=""):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("UI item name must be a non-empty string")
        self.items[name] = {"reviewed": bool(reviewed), "notes": str(notes)}
        return dict(self.items[name])

    def missing_items(self):
        return [name for name in self.REQUIRED_ITEMS if name not in self.items]

    def pending_items(self):
        return [name for name, item in self.items.items() if not item["reviewed"]]

    def summary(self):
        missing = self.missing_items()
        pending = self.pending_items()
        reviewed_required = sum(
            name in self.items and self.items[name]["reviewed"]
            for name in self.REQUIRED_ITEMS
        )
        return {
            "required_items": len(self.REQUIRED_ITEMS),
            "reviewed_required_items": reviewed_required,
            "missing_items": missing,
            "pending_items": pending,
            "ui_review_complete": not missing and not pending,
        }

    def reset(self):
        self.items.clear()


def create_ui_finalization_diagnostics():
    return UIFinalizationDiagnostics()
