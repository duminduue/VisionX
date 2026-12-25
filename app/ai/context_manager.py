"""Context-aware command interpretation helpers for VisionX."""

from __future__ import annotations

from dataclasses import dataclass, field
from time import time


@dataclass
class InteractionContext:
    active_application: str | None = None
    active_window: str | None = None
    last_intent: str | None = None
    last_target: str | None = None
    recent_commands: list[str] = field(default_factory=list)
    timestamp: float = field(default_factory=time)


class ContextAwareCommandInterpreter:
    """Resolve simple contextual references while remaining deterministic."""

    def __init__(self, context=None):
        self.context = context or InteractionContext()

    def update_context(self, *, active_application=None, active_window=None, intent=None, target=None):
        if active_application is not None:
            self.context.active_application = active_application
        if active_window is not None:
            self.context.active_window = active_window
        if intent is not None:
            self.context.last_intent = intent
        if target is not None:
            self.context.last_target = target
        self.context.timestamp = time()

    def resolve_target(self, phrase: str) -> str | None:
        normalized = phrase.strip().lower()
        if normalized in ("it", "that app", "the app", "current app"):
            return self.context.active_application
        if normalized in ("that window", "current window", "this window"):
            return self.context.active_window
        if normalized in ("same app", "previous app", "last app"):
            return self.context.last_target or self.context.active_application
        return phrase.strip() or None

    def record_command(self, command_text: str, intent=None, target=None):
        text = command_text.strip()
        if text:
            self.context.recent_commands.append(text)
            self.context.recent_commands = self.context.recent_commands[-10:]
        self.update_context(intent=intent, target=target)


def create_context_aware_interpreter(context=None):
    return ContextAwareCommandInterpreter(context)
