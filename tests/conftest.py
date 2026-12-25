"""Shared, hardware-free fixtures for VisionX automated tests."""

from pathlib import Path
from tempfile import TemporaryDirectory

import pytest


@pytest.fixture
def temporary_project_dir():
    """Provide an isolated temporary directory for file/config tests."""
    with TemporaryDirectory(prefix="visionx_test_") as directory:
        yield Path(directory)


@pytest.fixture
def synthetic_hand_landmarks():
    """Small deterministic landmark sample for algorithm tests."""
    return [
        (0.50, 0.90, 0.00),
        (0.45, 0.75, 0.00),
        (0.40, 0.60, 0.00),
        (0.35, 0.45, 0.00),
        (0.30, 0.30, 0.00),
    ]


@pytest.fixture
def fake_device_status():
    """Hardware-independent device state for mocked integration tests."""
    return {
        "webcam": {"available": True, "connected": True},
        "microphone": {"available": True, "connected": True},
        "tracking": {"active": False, "paused": False},
    }


@pytest.fixture
def deterministic_command_samples():
    """Reusable command examples for command interpreter tests."""
    return [
        ("open notepad", "launch_app", "notepad"),
        ("close window", "close_window", None),
        ("scroll down", "scroll", "down"),
    ]
