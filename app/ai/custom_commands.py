"""User-defined command aliases for VisionX."""

from __future__ import annotations


class CustomCommandRegistry:
    def __init__(self):
        self._commands: dict[str, str] = {}

    @staticmethod
    def _normalize(command):
        return " ".join(str(command).strip().lower().split())

    def add(self, phrase, action):
        key = self._normalize(phrase)
        value = str(action).strip()
        if not key or not value:
            raise ValueError("command phrase and action cannot be empty")
        self._commands[key] = value
        return value

    def resolve(self, phrase):
        return self._commands.get(self._normalize(phrase))

    def remove(self, phrase):
        return self._commands.pop(self._normalize(phrase), None) is not None

    def list_commands(self):
        return dict(self._commands)

    def clear(self):
        self._commands.clear()


def create_custom_command_registry():
    return CustomCommandRegistry()
