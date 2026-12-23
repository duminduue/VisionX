"""Unit tests for Whisper configuration without loading model weights."""

import sys
from types import SimpleNamespace

import pytest

from app.voice.whisper_config import WhisperConfig, load_whisper_model


@pytest.mark.parametrize("model", ["tiny", "base", "small", "medium", "large"])
def test_supported_model_sizes(model):
    assert WhisperConfig(model_name=model).model_name == model


def test_invalid_model_size_rejected():
    with pytest.raises(ValueError):
        WhisperConfig(model_name="unknown")


def test_invalid_device_rejected():
    with pytest.raises(ValueError):
        WhisperConfig(device="tpu")


def test_invalid_task_rejected():
    with pytest.raises(ValueError):
        WhisperConfig(task="summarize")


def test_loader_calls_whisper_with_config(monkeypatch):
    fake_model = object()
    fake_whisper = SimpleNamespace(
        load_model=lambda name, device: (name, device, fake_model)
    )
    monkeypatch.setitem(sys.modules, "whisper", fake_whisper)
    result = load_whisper_model(WhisperConfig(model_name="tiny", device="cpu"))
    assert result == ("tiny", "cpu", fake_model)


def test_loader_gives_install_hint_when_package_missing(monkeypatch):
    monkeypatch.delitem(sys.modules, "whisper", raising=False)
    real_import = __import__

    def fake_import(name, *args, **kwargs):
        if name == "whisper":
            raise ImportError("not installed")
        return real_import(name, *args, **kwargs)

    monkeypatch.setattr("builtins.__import__", fake_import)
    with pytest.raises(RuntimeError, match="openai-whisper"):
        load_whisper_model()
