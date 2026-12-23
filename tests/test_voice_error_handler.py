"""Tests for centralized voice command error handling."""

from app.voice.voice_error_handler import VoiceErrorHandler


def test_microphone_error_has_actionable_message():
    result = VoiceErrorHandler().handle("microphone_unavailable")

    assert not result.success
    assert "microphone" in result.user_message.lower()
    assert result.error_code == "microphone_unavailable"


def test_recognition_error_message():
    result = VoiceErrorHandler().handle("recognition_failed")

    assert "understand" in result.user_message.lower()


def test_empty_transcription_message():
    result = VoiceErrorHandler().handle("empty_transcription")

    assert "no speech" in result.user_message.lower()


def test_unknown_command_message():
    result = VoiceErrorHandler().handle("unknown_command")

    assert "command" in result.user_message.lower()


def test_unknown_error_uses_safe_fallback():
    result = VoiceErrorHandler().handle("new_error", "internal details")

    assert not result.success
    assert result.error_code == "new_error"
    assert "unexpected" in result.user_message.lower()
    assert result.details == "internal details"


def test_known_errors_are_recoverable():
    handler = VoiceErrorHandler()

    assert handler.is_recoverable("recognition_failed")
    assert handler.is_recoverable("microphone_unavailable")


def test_unknown_error_is_not_marked_recoverable():
    assert not VoiceErrorHandler().is_recoverable("unknown_error")


def test_exception_is_converted_to_result():
    result = VoiceErrorHandler().format_exception(RuntimeError("backend fault"))

    assert not result.success
    assert result.error_code == "command_execution_failed"
    assert result.details == "backend fault"
    assert "could not be completed" in result.user_message.lower()
