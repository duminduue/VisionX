"""Tests for the optional VisionX AI assistant integration."""

from app.ai.optional_ai_assistant import OptionalAIAssistant


class FakeProvider:
    def interpret(self, text):
        return {"intent": "open_app", "target": text}


class BrokenProvider:
    def interpret(self, text):
        raise RuntimeError("service unavailable")


def test_assistant_is_disabled_by_default():
    result = OptionalAIAssistant(provider=FakeProvider()).interpret("notepad")
    assert result["status"] == "unavailable"


def test_enabled_assistant_returns_proposal():
    result = OptionalAIAssistant(provider=FakeProvider(), enabled=True).interpret("notepad")
    assert result["status"] == "proposal"
    assert result["proposal"]["intent"] == "open_app"


def test_empty_input_is_rejected():
    assert OptionalAIAssistant(enabled=True).interpret(" ")["status"] == "rejected"


def test_invalid_provider_output_is_rejected():
    class InvalidProvider:
        def interpret(self, text):
            return []

    result = OptionalAIAssistant(provider=InvalidProvider(), enabled=True).interpret("hello")
    assert result["reason"] == "invalid_provider_output"


def test_provider_error_returns_safe_error():
    result = OptionalAIAssistant(provider=BrokenProvider(), enabled=True).interpret("hello")
    assert result["reason"] == "provider_failed"


def test_provider_error_uses_local_fallback():
    result = OptionalAIAssistant(provider=BrokenProvider(), enabled=True, fallback=lambda text: "local:" + text).interpret("hello")
    assert result == {"status": "fallback", "result": "local:hello"}


def test_disabled_assistant_can_use_fallback():
    result = OptionalAIAssistant(fallback=lambda text: text.upper()).interpret("hello")
    assert result == {"status": "fallback", "result": "HELLO"}


def test_assistant_does_not_execute_proposal_directly():
    result = OptionalAIAssistant(provider=FakeProvider(), enabled=True).interpret("notepad")
    assert "execution" not in result
    assert result["status"] == "proposal"
