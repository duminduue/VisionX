"""Safe webcam diagnostics with injectable capture backend."""

from __future__ import annotations


class WebcamDiagnostics:
    def __init__(self, capture_factory=None, camera_index=0, width=None, height=None):
        self.capture_factory = capture_factory
        self.camera_index = int(camera_index)
        self.width = width
        self.height = height

    def check(self):
        if self.capture_factory is None:
            return {"available": False, "status": "backend_unconfigured", "frame_ok": False}
        capture = None
        try:
            capture = self.capture_factory(self.camera_index)
            if capture is None or not capture.isOpened():
                return {"available": False, "status": "camera_unavailable", "frame_ok": False}
            if self.width is not None:
                capture.set(3, int(self.width))
            if self.height is not None:
                capture.set(4, int(self.height))
            success, frame = capture.read()
            frame_ok = bool(success and frame is not None and getattr(frame, "size", 0) > 0)
            return {
                "available": True,
                "status": "ready" if frame_ok else "frame_read_failed",
                "frame_ok": frame_ok,
                "width": int(frame.shape[1]) if frame_ok and len(frame.shape) >= 2 else None,
                "height": int(frame.shape[0]) if frame_ok and len(frame.shape) >= 2 else None,
            }
        except Exception as exc:
            return {"available": False, "status": "diagnostic_error", "frame_ok": False,
                    "error": f"{type(exc).__name__}: {exc}"}
        finally:
            if capture is not None:
                try:
                    capture.release()
                except Exception:
                    pass


def create_webcam_diagnostics(**kwargs):
    return WebcamDiagnostics(**kwargs)
