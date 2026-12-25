"""Structural checks for VisionX project demonstration plan."""

from pathlib import Path


DOC = Path(__file__).resolve().parents[1] / "docs" / "project_demo_plan.md"


def test_demo_plan_exists():
    assert DOC.is_file()


def test_plan_has_demonstration_objective():
    assert "Demonstration objective" in DOC.read_text(encoding="utf-8")


def test_plan_covers_desktop_ui():
    assert "desktop dashboard" in DOC.read_text(encoding="utf-8")


def test_plan_covers_gesture_demo():
    assert "gesture-based pointer movement" in DOC.read_text(encoding="utf-8")


def test_plan_covers_eye_and_voice_demo():
    text = DOC.read_text(encoding="utf-8")
    assert "eye calibration" in text
    assert "voice commands" in text


def test_plan_covers_unified_interaction():
    assert "unified mode/priority/conflict handling" in DOC.read_text(encoding="utf-8")


def test_plan_covers_safety_controls():
    text = DOC.read_text(encoding="utf-8")
    assert "emergency stop" in text
    assert "harmless and reversible" in text


def test_plan_has_equipment_and_preparation():
    assert "Equipment and preparation" in DOC.read_text(encoding="utf-8")


def test_plan_has_evidence_checklist():
    assert "Evidence checklist" in DOC.read_text(encoding="utf-8")


def test_plan_warns_against_overclaiming_metrics():
    assert "synthetic test results" in DOC.read_text(encoding="utf-8")
