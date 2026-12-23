"""Tests for Whisper transcription wrapper using a fake model."""

from pathlib import Path

import pytest

from app.voice.speech_recognizer import SpeechRecognizer, TranscriptionResult
from app.voice.whisper_config import WhisperConfig


class FakeWhisperModel:
    def __init__(self):
        self.calls = []

    def transcribe(self, path, **kwargs):
        self.calls.append((path, kwargs))
        return {"text": "  open calculator  ", "language": "en"}


def test_recognizer_transcribes_and_strips_text(tmp_path):
    audio = tmp_path / "sample.wav"
    audio.write_bytes(b"fake audio")
    model = FakeWhisperModel()
    recognizer = SpeechRecognizer(WhisperConfig(), model=model)
    result = recognizer.transcribe(audio)
    assert result == TranscriptionResult("open calculator", "en")
    assert model.calls[0][0] == str(audio)


def test_recognizer_passes_language_and_task(tmp_path):
    audio = tmp_path / "sample.wav"
    audio.write_bytes(b"audio")
    model = FakeWhisperModel()
    recognizer = SpeechRecognizer(WhisperConfig(language="si", task="translate"), model=model)
    recognizer.transcribe(audio)
    assert model.calls[0][1] == {"language": "si", "task": "translate"}


def test_missing_audio_file_raises():
    recognizer = SpeechRecognizer(model=FakeWhisperModel())
    with pytest.raises(FileNotFoundError):
        recognizer.transcribe("does-not-exist.wav")


def test_model_load_is_lazy_and_only_once(monkeypatch, tmp_path):
    audio = tmp_path / "audio.wav"
    audio.write_bytes(b"audio")
    model = FakeWhisperModel()
    calls = []
    monkeypatch.setattr("app.voice.speech_recognizer.load_whisper_model", lambda config: calls.append(config) or model)
    recognizer = SpeechRecognizer()
    assert not recognizer.loaded
    recognizer.transcribe(audio)
    recognizer.transcribe(audio)
    assert recognizer.loaded
    assert len(calls) == 1


def test_empty_transcription_returns_empty_text(tmp_path):
    audio = tmp_path / "audio.wav"
    audio.write_bytes(b"audio")
    model = FakeWhisperModel()
    model.transcribe = lambda path, **kwargs: {"text": " ", "language": "en"}
    result = SpeechRecognizer(model=model).transcribe(audio)
    assert result.text == ""
