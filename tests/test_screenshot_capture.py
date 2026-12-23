"""Tests for voice screenshot capture."""

from datetime import datetime

from app.voice.screenshot_capture import ScreenshotCapture


class FakeImage:
    def __init__(self):
        self.saved_to = None

    def save(self, path):
        self.saved_to = path


def fixed_clock():
    return datetime(2026, 12, 23, 10, 30, 0, 123456)


def test_capture_saves_png_to_output_folder(tmp_path):
    image = FakeImage()
    result = ScreenshotCapture(
        output_dir=tmp_path, capture=lambda: image, clock=fixed_clock
    ).capture_screenshot()

    assert result.success
    assert result.path.endswith(".png")
    assert image.saved_to is not None
    assert "visionx_screenshot_" in result.path


def test_capture_creates_missing_output_directory(tmp_path):
    output = tmp_path / "new" / "screens"
    result = ScreenshotCapture(
        output_dir=output, capture=FakeImage, clock=fixed_clock
    ).capture_screenshot()

    assert result.success
    assert output.exists()


def test_invalid_capture_object_returns_error(tmp_path):
    result = ScreenshotCapture(
        output_dir=tmp_path, capture=lambda: object(), clock=fixed_clock
    ).capture_screenshot()

    assert not result.success
    assert "invalid image" in result.message.lower()


def test_capture_backend_error_is_reported(tmp_path):
    def fail():
        raise OSError("capture device error")

    result = ScreenshotCapture(
        output_dir=tmp_path, capture=fail, clock=fixed_clock
    ).capture_screenshot()

    assert not result.success
    assert "screenshot failed" in result.message.lower()


def test_save_error_is_reported(tmp_path):
    class BrokenImage:
        def save(self, path):
            raise OSError("disk full")

    result = ScreenshotCapture(
        output_dir=tmp_path, capture=BrokenImage, clock=fixed_clock
    ).capture_screenshot()

    assert not result.success
    assert "disk full" in result.message


def test_timestamp_is_used_in_filename(tmp_path):
    result = ScreenshotCapture(
        output_dir=tmp_path, capture=FakeImage, clock=fixed_clock
    ).capture_screenshot()

    assert "20261223_103000_123456" in result.path
