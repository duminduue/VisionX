"""Audio input configuration and microphone enumeration helpers."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class AudioInputConfig:
    sample_rate: int = 16000
    channels: int = 1
    chunk_seconds: float = 5.0
    device_index: int | None = None

    def __post_init__(self) -> None:
        if self.sample_rate not in {8000, 16000, 22050, 44100, 48000}:
            raise ValueError("unsupported sample rate")
        if self.channels not in {1, 2}:
            raise ValueError("channels must be 1 or 2")
        if self.chunk_seconds <= 0:
            raise ValueError("chunk_seconds must be positive")
        if self.device_index is not None and self.device_index < 0:
            raise ValueError("device_index must be non-negative")


def list_microphones() -> list[dict[str, Any]]:
    """Return available input devices using sounddevice; import is lazy."""
    try:
        import sounddevice as sd
    except ImportError as exc:
        raise RuntimeError(
            "Audio input package missing. Install it with: python -m pip install sounddevice"
        ) from exc

    devices = sd.query_devices()
    return [
        {"index": index, "name": device["name"], "max_input_channels": device["max_input_channels"]}
        for index, device in enumerate(devices)
        if int(device.get("max_input_channels", 0)) > 0
    ]
