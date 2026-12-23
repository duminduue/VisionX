"""Configuration and lazy loading helper for Whisper speech recognition."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class WhisperConfig:
    model_name: str = "base"
    device: str = "cpu"
    language: str | None = "en"
    task: str = "transcribe"

    def __post_init__(self) -> None:
        if self.model_name not in {"tiny", "base", "small", "medium", "large"}:
            raise ValueError("unsupported Whisper model size")
        if self.device not in {"cpu", "cuda"}:
            raise ValueError("device must be cpu or cuda")
        if self.task not in {"transcribe", "translate"}:
            raise ValueError("task must be transcribe or translate")


def load_whisper_model(config: WhisperConfig = WhisperConfig()):
    """Load OpenAI Whisper on demand; requires the 'openai-whisper' package."""
    try:
        import whisper
    except ImportError as exc:
        raise RuntimeError(
            "Whisper is not installed. Install it with: python -m pip install openai-whisper"
        ) from exc
    return whisper.load_model(config.model_name, device=config.device)
