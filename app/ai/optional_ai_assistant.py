"""Optional AI assistant provider interface for VisionX."""

from __future__ import annotations

from typing import Protocol


class AssistantProvider(Protocol):
    def interpret(self, text: str) -> dict:
        """Return a structured command proposal."""


class OptionalAIAssistant:
    """Use an explicitly enabled provider, otherwise return a safe local fallback."""

    def __init__(self, provider=None, enabled=False, fallback=None):
        self.provider = provider
        self.enabled = bool(enabled)
        self.fallback = fallback

    def interpret(self, text):
        command = str(text).strip()
        if not command:
            return {"status": "rejected", "reason": "empty_input"}
        if not self.enabled or self.provider is None:
            if self.fallback is not None:
                result = self.fallback(command)
                return {"status": "fallback", "result": result}
            return {"status": "unavailable", "reason": "assistant_disabled"}
        try:
            proposal = self.provider.interpret(command)
        except Exception:
            if self.fallback is not None:
                return {"status": "fallback", "result": self.fallback(command)}
            return {"status": "error", "reason": "provider_failed"}
        if not isinstance(proposal, dict) or not proposal:
            return {"status": "rejected", "reason": "invalid_provider_output"}
        return {"status": "proposal", "proposal": proposal}


def create_optional_ai_assistant(provider=None, enabled=False, fallback=None):
    return OptionalAIAssistant(provider=provider, enabled=enabled, fallback=fallback)
