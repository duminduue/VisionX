"""Structural checks for the VisionX Windows installation guide."""

from pathlib import Path


GUIDE = Path(__file__).resolve().parents[1] / "docs" / "windows_installation_guide.md"


def test_installation_guide_exists():
    assert GUIDE.is_file()


def test_guide_mentions_supported_windows():
    text = GUIDE.read_text(encoding="utf-8")
    assert "Windows 10" in text and "Windows 11" in text


def test_guide_mentions_python_setup():
    text = GUIDE.read_text(encoding="utf-8")
    assert "Python 3.12" in text
    assert "python -m venv .venv" in text


def test_guide_mentions_repository_clone():
    assert "git clone https://github.com/duminduue/VisionX.git" in GUIDE.read_text(encoding="utf-8")


def test_guide_mentions_test_command():
    assert "python -m pytest -v" in GUIDE.read_text(encoding="utf-8")


def test_guide_includes_planned_installer_steps():
    text = GUIDE.read_text(encoding="utf-8")
    assert "Planned installer workflow" in text
    assert "GitHub Releases" in text


def test_guide_includes_privacy_and_safety():
    text = GUIDE.read_text(encoding="utf-8")
    assert "Safety and privacy" in text
    assert "Do not package API keys" in text


def test_guide_includes_troubleshooting():
    assert "Troubleshooting" in GUIDE.read_text(encoding="utf-8")


def test_guide_is_honest_about_draft_status():
    assert "draft guide" in GUIDE.read_text(encoding="utf-8")


def test_guide_warns_about_real_package_validation():
    assert "real packaged build" in GUIDE.read_text(encoding="utf-8")
