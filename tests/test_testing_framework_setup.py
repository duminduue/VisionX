"""Checks that the VisionX pytest framework configuration is present and usable."""

from pathlib import Path


def test_pytest_config_exists():
    assert Path("pytest.ini").exists()


def test_pytest_config_declares_tests_directory_and_discovery():
    config = Path("pytest.ini").read_text(encoding="utf-8")
    assert "testpaths = tests" in config
    assert "python_files = test_*.py" in config


def test_pytest_config_declares_phase_09_markers():
    config = Path("pytest.ini").read_text(encoding="utf-8")
    for marker in ("unit:", "integration:", "hardware:", "system:", "performance:", "slow:"):
        assert marker in config


def test_shared_fixture_file_exists():
    assert Path("tests/conftest.py").exists()


def test_shared_fixtures_include_synthetic_landmarks_and_fake_devices():
    content = Path("tests/conftest.py").read_text(encoding="utf-8")
    assert "synthetic_hand_landmarks" in content
    assert "fake_device_status" in content
    assert "deterministic_command_samples" in content


def test_shared_fixtures_are_hardware_free():
    content = Path("tests/conftest.py").read_text(encoding="utf-8")
    assert "Hardware-independent device state" in content
    assert "TemporaryDirectory" in content
