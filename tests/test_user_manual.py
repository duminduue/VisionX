"""Structural checks for the VisionX user manual."""

from pathlib import Path


MANUAL = Path(__file__).resolve().parents[1] / "docs" / "user_manual.md"


def test_user_manual_exists():
    assert MANUAL.is_file()


def test_manual_describes_visionx():
    assert "Windows desktop application" in MANUAL.read_text(encoding="utf-8")


def test_manual_covers_interaction_modes():
    text = MANUAL.read_text(encoding="utf-8")
    for mode in ("Gesture", "Eye tracking", "Voice assistant", "Unified interaction"):
        assert mode in text


def test_manual_covers_startup_steps():
    assert "Getting started" in MANUAL.read_text(encoding="utf-8")


def test_manual_covers_calibration():
    assert "Calibration and setup" in MANUAL.read_text(encoding="utf-8")


def test_manual_covers_pause_and_safety():
    text = MANUAL.read_text(encoding="utf-8")
    assert "Controls and safety" in text
    assert "emergency stop" in text


def test_manual_covers_ai_privacy():
    text = MANUAL.read_text(encoding="utf-8")
    assert "External AI integrations are optional" in text
    assert "API keys" in text


def test_manual_covers_troubleshooting():
    assert "Troubleshooting" in MANUAL.read_text(encoding="utf-8")


def test_manual_discloses_draft_limitations():
    assert "This manual is a draft" in MANUAL.read_text(encoding="utf-8")


def test_manual_does_not_claim_full_runtime_validation():
    assert "does not claim" in MANUAL.read_text(encoding="utf-8")
