"""Whisper-backed speech transcription service."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

from app.voice.whisper_config import WhisperConfig, load_whisper_model


@dataclass(frozen=True)
class TranscriptionResult:
    text: str
    language: str | None = None


class SpeechRecognizer:
    """Transcribe an audio file using a lazily loaded Whisper model."""

    def __init__(self, config: WhisperConfig = WhisperConfig(), model: Any = None):
        self.config = config
        self._model = model

    @property
    def loaded(self) -> bool:
        return self._model is not None

    def load(self) -> None:
        if self._model is None:
            self._model = load_whisper_model(self.config)

    def transcribe(self, audio_path: str | Path) -> TranscriptionResult:
        path = Path(audio_path)
        if not path.is_file():
            raise FileNotFoundError(f"Audio file not found: {path}")
        self.load()
        result = self._model.transcribe(
            str(path),
            language=self.config.language,
            task=self.config.task,
        )
        text = str(result.get("text", "")).strip()
        language = result.get("language")
        return TranscriptionResult(text=text, language=language)
