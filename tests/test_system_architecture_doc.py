"""Structural checks for VisionX system architecture documentation."""

from pathlib import Path


DOC = Path(__file__).resolve().parents[1] / "docs" / "system_architecture.md"


def test_architecture_document_exists():
    assert DOC.is_file()


def test_document_covers_input_perception_layer():
    text = DOC.read_text(encoding="utf-8")
    assert "Input and perception layer" in text
    assert "Gesture / hand tracking" in text


def test_document_covers_adapter_layer():
    assert "Input adapter layer" in DOC.read_text(encoding="utf-8")


def test_document_covers_unified_interaction_layer():
    text = DOC.read_text(encoding="utf-8")
    assert "Unified interaction layer" in text
    assert "Conflict resolution" in text


def test_document_covers_command_execution_safety():
    text = DOC.read_text(encoding="utf-8")
    assert "Command execution and safety layer" in text
    assert "Windows automation" in text


def test_document_covers_ai_assistant_layer():
    assert "AI assistant layer" in DOC.read_text(encoding="utf-8")


def test_document_covers_desktop_ui_layer():
    assert "Desktop UI layer" in DOC.read_text(encoding="utf-8")


def test_document_explains_event_flow():
    assert "Conceptual event flow" in DOC.read_text(encoding="utf-8")


def test_document_lists_safety_principles():
    text = DOC.read_text(encoding="utf-8")
    assert "emergency-stop" in text
    assert "API keys" in text


def test_document_discloses_integration_validation_status():
    text = DOC.read_text(encoding="utf-8")
    assert "not evidence of complete real-time integration" in text
