"""Context-driven command suggestions for VisionX."""

from __future__ import annotations


class CommandSuggestionEngine:
    DEFAULTS = {
        "idle": ("start tracking", "open settings", "help"),
        "gesture": ("pause tracking", "change sensitivity", "help"),
        "eye": ("calibrate eye tracking", "pause tracking", "help"),
        "voice": ("show voice commands", "pause tracking", "help"),
        "paused": ("resume tracking", "open settings", "help"),
        "error": ("retry", "open diagnostics", "help"),
    }

    def __init__(self, suggestions=None):
        self._suggestions = dict(self.DEFAULTS)
        if suggestions:
            for context, commands in suggestions.items():
                self.set_suggestions(context, commands)

    def set_suggestions(self, context, commands):
        key = str(context).strip().lower()
        values = tuple(str(command).strip() for command in commands if str(command).strip())
        if not key:
            raise ValueError("context cannot be empty")
        self._suggestions[key] = values

    def suggest(self, context, limit=3):
        key = str(context).strip().lower()
        try:
            count = int(limit)
        except (TypeError, ValueError):
            return ()
        if count <= 0:
            return ()
        return self._suggestions.get(key, self._suggestions["idle"])[:count]


def create_command_suggestion_engine(suggestions=None):
    return CommandSuggestionEngine(suggestions=suggestions)
