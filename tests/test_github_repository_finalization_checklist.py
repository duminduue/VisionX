"""Structural tests for VisionX GitHub repository finalization checklist."""

from pathlib import Path

DOC = Path(__file__).resolve().parents[1] / "docs" / "github_repository_finalization_checklist.md"


def test_checklist_exists():
    assert DOC.is_file()


def test_checklist_covers_readme_and_repository_presentation():
    text = DOC.read_text(encoding="utf-8")
    assert "README" in text
    assert "Repository presentation" in text


def test_checklist_covers_secrets():
    assert "API keys, passwords, tokens" in DOC.read_text(encoding="utf-8")


def test_checklist_covers_local_artifacts():
    assert "virtual environments" in DOC.read_text(encoding="utf-8")


def test_checklist_covers_dependencies_and_versions():
    assert "dependency files" in DOC.read_text(encoding="utf-8")


def test_checklist_covers_full_pytest_suite():
    assert "full pytest suite" in DOC.read_text(encoding="utf-8")


def test_checklist_separates_tests_from_hardware_validation():
    assert "live webcam, microphone, and desktop automation validation" in DOC.read_text(encoding="utf-8")


def test_checklist_covers_known_limitations():
    assert "known limitations" in DOC.read_text(encoding="utf-8")


def test_checklist_covers_release_notes_and_tag():
    text = DOC.read_text(encoding="utf-8")
    assert "release notes" in text
    assert "VisionX V5.0" in text


def test_checklist_warns_not_to_claim_unverified_completion():
    assert "Do not mark this checklist complete" in DOC.read_text(encoding="utf-8")
