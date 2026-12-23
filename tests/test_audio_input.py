"""Tests for audio input settings and microphone listing."""

import sys
from types import SimpleNamespace

import pytest

from app.voice.audio_input import AudioInputConfig, list_microphones


def test_default_audio_config():
    config = AudioInputConfig()
    assert config.sample_rate == 16000
    assert config.channels == 1
    assert config.chunk_seconds == 5.0


@pytest.mark.parametrize("rate", [8000, 16000, 22050, 44100, 48000])
def test_supported_sample_rates(rate):
    assert AudioInputConfig(sample_rate=rate).sample_rate == rate


def test_invalid_sample_rate_rejected():
    with pytest.raises(ValueError):
        AudioInputConfig(sample_rate=12345)


def test_invalid_channel_count_rejected():
    with pytest.raises(ValueError):
        AudioInputConfig(channels=3)


def test_invalid_chunk_duration_rejected():
    with pytest.raises(ValueError):
        AudioInputConfig(chunk_seconds=0)


def test_negative_device_index_rejected():
    with pytest.raises(ValueError):
        AudioInputConfig(device_index=-1)


def test_microphone_listing_returns_input_devices(monkeypatch):
    fake = SimpleNamespace(query_devices=lambda: [
        {"name": "Mic A", "max_input_channels": 1},
        {"name": "Output only", "max_input_channels": 0},
        {"name": "Mic B", "max_input_channels": 2},
    ])
    monkeypatch.setitem(sys.modules, "sounddevice", fake)
    assert list_microphones() == [
        {"index": 0, "name": "Mic A", "max_input_channels": 1},
        {"index": 2, "name": "Mic B", "max_input_channels": 2},
    ]


def test_missing_sounddevice_has_install_hint(monkeypatch):
    monkeypatch.delitem(sys.modules, "sounddevice", raising=False)
    real_import = __import__

    def fake_import(name, *args, **kwargs):
        if name == "sounddevice":
            raise ImportError("missing")
        return real_import(name, *args, **kwargs)

    monkeypatch.setattr("builtins.__import__", fake_import)
    with pytest.raises(RuntimeError, match="sounddevice"):
        list_microphones()
