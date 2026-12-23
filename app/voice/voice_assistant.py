"""Integration facade for the VisionX voice assistant command pipeline."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

from app.voice.command_classifier import CommandClassifier
from app.voice.command_processor import CommandProcessor
from app.voice.voice_error_handler import VoiceErrorHandler


@dataclass(frozen=True)
class VoiceAssistantResult:
    success: bool
    transcript: str = ""
    intent: str = ""
    category: str = ""
    message: str = ""
    error_code: str = ""


class VoiceAssistant:
    """Process recognized text, classify the intent, and dispatch an action."""

    def __init__(
        self,
        command_processor: CommandProcessor | None = None,
        command_classifier: CommandClassifier | None = None,
        action_handlers: dict[str, Callable[[object], object]] | None = None,
        error_handler: VoiceErrorHandler | None = None,
    ) -> None:
        self._processor = command_processor or CommandProcessor()
        self._classifier = command_classifier or CommandClassifier()
        self._handlers = action_handlers or {}
        self._errors = error_handler or VoiceErrorHandler()

    def process_transcript(self, transcript: str) -> VoiceAssistantResult:
        if not transcript or not transcript.strip():
            error = self._errors.handle("empty_transcription")
            return VoiceAssistantResult(False, message=error.user_message, error_code=error.error_code)

        try:
            command = self._processor.process(transcript)
            classification = self._classifier.classify(command)
        except (RuntimeError, ValueError, TypeError) as exc:
            error = self._errors.format_exception(exc)
            return VoiceAssistantResult(
                False, transcript=transcript, message=error.user_message,
                error_code=error.error_code,
            )

        intent = getattr(command, "intent", "")
        category = getattr(classification, "category", "")
        valid = getattr(classification, "valid", True)
        if not valid:
            error = self._errors.handle("unknown_command", getattr(classification, "message", ""))
            return VoiceAssistantResult(
                False, transcript=transcript, intent=intent, category=str(category),
                message=error.user_message, error_code=error.error_code,
            )

        handler = self._handlers.get(intent)
        if handler is None:
            return VoiceAssistantResult(
                False, transcript=transcript, intent=intent, category=str(category),
                message=f"No action handler configured for intent: {intent}",
                error_code="command_execution_failed",
            )

        try:
            handler(command)
        except (RuntimeError, OSError, ValueError, TypeError) as exc:
            error = self._errors.format_exception(exc)
            return VoiceAssistantResult(
                False, transcript=transcript, intent=intent, category=str(category),
                message=error.user_message, error_code=error.error_code,
            )

        return VoiceAssistantResult(
            True, transcript=transcript, intent=intent, category=str(category),
            message=f"Executed voice command: {intent}",
        )
