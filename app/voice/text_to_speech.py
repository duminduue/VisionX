"""Text-to-speech feedback wrapper for VisionX."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable


@dataclass(frozen=True)
class SpeechOutputResult:
    success: bool
    text: str = ""
    message: str = ""


class TextToSpeech:
    """Provide simple speech feedback using an injectable speech engine."""

    def __init__(
        self,
        speak_callable: Callable[[str], object] | None = None,
        enabled: bool = True,
    ) -> None:
        self._speak_callable = speak_callable
        self.enabled = enabled

    def speak(self, text: str) -> SpeechOutputResult:
        cleaned = text.strip() if text else ""
        if not cleaned:
            return SpeechOutputResult(False, message="Speech text cannot be empty.")
        if not self.enabled:
            return SpeechOutputResult(False, text=cleaned, message="Speech feedback is disabled.")
        if self._speak_callable is None:
            return SpeechOutputResult(False, text=cleaned, message="No speech engine configured.")

        try:
            self._speak_callable(cleaned)
        except (RuntimeError, OSError, ValueError) as exc:
            return SpeechOutputResult(
                False, text=cleaned, message=f"Speech output failed: {exc}"
            )

        return SpeechOutputResult(True, text=cleaned, message="Speech feedback completed.")

    def set_enabled(self, enabled: bool) -> None:
        self.enabled = bool(enabled)
