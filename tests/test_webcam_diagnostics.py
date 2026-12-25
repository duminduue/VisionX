"""Unit tests for webcam diagnostics using a fake capture device."""

from app.core.webcam_diagnostics import WebcamDiagnostics


class FakeCapture:
    def __init__(self, opened=True, read_ok=True, frame=None):
        self.opened = opened
        self.read_ok = read_ok
        self.frame = frame if frame is not None else FakeFrame()
        self.released = False
        self.settings = []

    def isOpened(self):
        return self.opened

    def set(self, prop, value):
        self.settings.append((prop, value))
        return True

    def read(self):
        return self.read_ok, self.frame

    def release(self):
        self.released = True


class FakeFrame:
    size = 640 * 480 * 3
    shape = (480, 640, 3)


def test_missing_backend_reports_unconfigured():
    result = WebcamDiagnostics().check()
    assert result["status"] == "backend_unconfigured"
    assert not result["available"]


def test_closed_camera_reports_unavailable():
    capture = FakeCapture(opened=False)
    result = WebcamDiagnostics(capture_factory=lambda index: capture).check()
    assert result["status"] == "camera_unavailable"
    assert capture.released


def test_successful_capture_reports_frame_dimensions():
    capture = FakeCapture()
    result = WebcamDiagnostics(capture_factory=lambda index: capture).check()
    assert result["status"] == "ready"
    assert result["frame_ok"]
    assert result["width"] == 640
    assert result["height"] == 480


def test_failed_frame_read_is_reported():
    capture = FakeCapture(read_ok=False)
    result = WebcamDiagnostics(capture_factory=lambda index: capture).check()
    assert result["status"] == "frame_read_failed"
    assert not result["frame_ok"]


def test_camera_index_is_passed_to_factory():
    received = []
    WebcamDiagnostics(capture_factory=lambda index: received.append(index) or FakeCapture(),
                      camera_index=2).check()
    assert received == [2]


def test_requested_resolution_is_applied():
    capture = FakeCapture()
    WebcamDiagnostics(capture_factory=lambda index: capture, width=1280, height=720).check()
    assert (3, 1280) in capture.settings
    assert (4, 720) in capture.settings


def test_capture_is_released_after_diagnostic():
    capture = FakeCapture()
    WebcamDiagnostics(capture_factory=lambda index: capture).check()
    assert capture.released


def test_backend_exception_is_captured_safely():
    result = WebcamDiagnostics(capture_factory=lambda index: (_ for _ in ()).throw(OSError("no camera"))).check()
    assert result["status"] == "diagnostic_error"
    assert "OSError" in result["error"]
