"""Finalization checklist for optional VisionX AI assistant integration."""

from __future__ import annotations


class AIAssistantFinalization:
    REQUIRED_ITEMS = (
        "assistant_interface",
        "intent_interpretation",
        "context_handling",
        "command_suggestions",
        "custom_command_support",
        "confidence_reporting",
        "error_fallback",
        "local_model_option_review",
        "llm_provider_option_review",
        "privacy_and_api_key_safety",
        "offline_behavior",
        "assistant_enable_disable_setting",
    )

    def __init__(self):
        self.items = {}

    def record_item(self, name, reviewed, notes=""):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("item name must be a non-empty string")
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
            "ai_assistant_finalized": not missing and not pending,
        }

    def reset(self):
        self.items.clear()


def create_ai_assistant_finalization():
    return AIAssistantFinalization()
