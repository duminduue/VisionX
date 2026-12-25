"""Structural tests for VisionX README finalization checklist."""

from pathlib import Path

DOC = Path(__file__).resolve().parents[1] / "docs" / "readme_finalization_checklist.md"


def test_checklist_exists():
    assert DOC.is_file()


def test_checklist_covers_project_description():
    assert "Project title and concise description" in DOC.read_text(encoding="utf-8")


def test_checklist_covers_capability_claims():
    assert "live hardware validation" in DOC.read_text(encoding="utf-8")


def test_checklist_covers_version_and_status():
    assert "Current project status and version" in DOC.read_text(encoding="utf-8")


def test_checklist_covers_setup_commands():
    assert "Developer setup" in DOC.read_text(encoding="utf-8")


def test_checklist_covers_test_command_and_evidence():
    assert "latest verified test result" in DOC.read_text(encoding="utf-8")


def test_checklist_covers_documentation_links():
    text = DOC.read_text(encoding="utf-8")
    assert "architecture" in text
    assert "demo plan" in text


def test_checklist_covers_privacy_and_safety():
    assert "safety controls, privacy" in DOC.read_text(encoding="utf-8")


def test_checklist_covers_known_limitations():
    assert "Known limitations" in DOC.read_text(encoding="utf-8")


def test_checklist_rejects_unverified_performance_claims():
    assert "unverified performance numbers" in DOC.read_text(encoding="utf-8")


def test_checklist_rejects_unbuilt_release_artifacts():
    assert "until it is built and tested" in DOC.read_text(encoding="utf-8")
