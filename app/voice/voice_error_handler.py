"""Centralized, user-friendly error handling for VisionX voice commands."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class VoiceErrorResult:
    success: bool
    error_code: str
    user_message: str
    details: str = ""


class VoiceErrorHandler:
    """Translate voice subsystem failures into safe actionable messages."""

    _MESSAGES = {
        "microphone_unavailable": "Microphone is unavailable. Check the audio input device.",
        "recognition_failed": "I couldn't understand the speech. Please try again.",
        "empty_transcription": "No speech was detected. Please speak clearly and try again.",
        "unknown_command": "I don't recognize that command. Please try a supported voice command.",
        "command_execution_failed": "The voice command could not be completed. Please try again.",
        "speech_output_failed": "Voice feedback is unavailable. You can continue using text feedback.",
    }

    def handle(self, error_code: str, details: str = "") -> VoiceErrorResult:
        normalized = error_code.strip().lower() if error_code else ""
        message = self._MESSAGES.get(normalized)
        if message is None:
            return VoiceErrorResult(
                False,
                normalized or "unknown_error",
                "An unexpected voice assistant error occurred.",
                details,
            )
        return VoiceErrorResult(False, normalized, message, details)

    def is_recoverable(self, error_code: str) -> bool:
        normalized = error_code.strip().lower() if error_code else ""
        return normalized in {
            "microphone_unavailable",
            "recognition_failed",
            "empty_transcription",
            "unknown_command",
            "command_execution_failed",
            "speech_output_failed",
        }

    def format_exception(self, exception: Exception) -> VoiceErrorResult:
        return self.handle("command_execution_failed", str(exception))
