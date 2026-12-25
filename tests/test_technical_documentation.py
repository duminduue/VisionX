"""Structural checks for VisionX technical documentation."""

from pathlib import Path


DOC = Path(__file__).resolve().parents[1] / "docs" / "technical_documentation.md"


def test_technical_documentation_exists():
    assert DOC.is_file()


def test_document_describes_project_stack():
    text = DOC.read_text(encoding="utf-8")
    for item in ("Python 3.12", "OpenCV", "MediaPipe", "PySide6", "Pytest"):
        assert item in text


def test_document_describes_repository_structure():
    text = DOC.read_text(encoding="utf-8")
    for path in ("app/core/", "app/ui/", "tests/", "docs/"):
        assert path in text


def test_document_explains_input_flow():
    assert "Input and interaction flow" in DOC.read_text(encoding="utf-8")


def test_document_covers_ai_assistant():
    assert "AI assistant" in DOC.read_text(encoding="utf-8")


def test_document_covers_testing_strategy():
    assert "Testing strategy" in DOC.read_text(encoding="utf-8")


def test_document_discloses_hardware_validation_boundary():
    text = DOC.read_text(encoding="utf-8")
    assert "real webcam/microphone accuracy" in text
    assert "must be run separately" in text


def test_document_covers_release_security():
    text = DOC.read_text(encoding="utf-8")
    assert "API keys" in text
    assert "emergency-stop" in text


def test_document_does_not_claim_live_llm_validation():
    assert "No claim of a trained production local model" in DOC.read_text(encoding="utf-8")


def test_document_mentions_release_candidate_acceptance_tests():
    assert "release candidate" in DOC.read_text(encoding="utf-8")
