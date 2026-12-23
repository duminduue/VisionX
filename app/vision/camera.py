"""Webcam capture and real-time frame processing for VisionX."""

from __future__ import annotations

from typing import Optional

import cv2

from app.vision.frame_processor import FrameProcessor
from app.vision.fps_monitor import FPSMonitor
from app.vision.hand_tracker import HandTracker


class Camera:
    """Open a webcam, process frames, and display FPS and hand landmarks."""

    SUPPORTED_RESOLUTIONS = {
        "720p": (1280, 720),
        "480p": (854, 480),
        "360p": (640, 360),
    }

    def __init__(self, camera_index: int = 0, width: int = 1280, height: int = 720) -> None:
        self.camera_index = camera_index
        self.width = width
        self.height = height
        self.capture: Optional[cv2.VideoCapture] = None
        self.processor = FrameProcessor(mirror=True)
        self.fps_monitor = FPSMonitor()
        self.hand_tracker = HandTracker()
        self.fps = 0.0

    @classmethod
    def from_resolution(cls, resolution: str = "720p", camera_index: int = 0) -> "Camera":
        """Create a camera using one of the supported resolution presets."""
        if resolution not in cls.SUPPORTED_RESOLUTIONS:
            choices = ", ".join(cls.SUPPORTED_RESOLUTIONS)
            raise ValueError(f"Unsupported resolution '{resolution}'. Choose: {choices}")
        width, height = cls.SUPPORTED_RESOLUTIONS[resolution]
        return cls(camera_index=camera_index, width=width, height=height)

    def open(self) -> bool:
        """Initialize webcam and request the configured resolution."""
        self.capture = cv2.VideoCapture(self.camera_index, cv2.CAP_DSHOW)
        if not self.capture.isOpened():
            self.capture.release()
            self.capture = cv2.VideoCapture(self.camera_index)

        if not self.capture.isOpened():
            print(f"[VisionX] ERROR: Could not open camera index {self.camera_index}.")
            return False

        self.capture.set(cv2.CAP_PROP_FRAME_WIDTH, self.width)
        self.capture.set(cv2.CAP_PROP_FRAME_HEIGHT, self.height)
        actual_width = int(self.capture.get(cv2.CAP_PROP_FRAME_WIDTH))
        actual_height = int(self.capture.get(cv2.CAP_PROP_FRAME_HEIGHT))
        print(f"[VisionX] Webcam initialized. Requested: {self.width}x{self.height}; actual: {actual_width}x{actual_height}.")
        self.fps_monitor.reset()
        print("[VisionX] FPS monitor initialized. Hand detection ready.")
        return True

    def process_frame(self, frame):
        """Prepare frame, detect hands, and add performance overlay."""
        frame = self.processor.process(frame)
        if frame is None:
            return None

        frame, hand_results = self.hand_tracker.process(frame)
        self.fps = self.fps_monitor.update()
        hand_count = len(hand_results.multi_hand_landmarks) if hand_results and hand_results.multi_hand_landmarks else 0

        cv2.putText(
            frame,
            f"VisionX | FPS: {self.fps:.1f} | {frame.shape[1]}x{frame.shape[0]} | Hands: {hand_count}",
            (15, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2,
            cv2.LINE_AA,
        )
        return frame

    def run(self) -> None:
        """Show a live camera window until the user presses Q or Esc."""
        if not self.open():
            self.close()
            return

        print("[VisionX] Live camera + hand detection running. Press Q or Esc to exit.")
        try:
            while self.capture is not None and self.capture.isOpened():
                success, frame = self.capture.read()
                if not success:
                    print("[VisionX] WARNING: Camera frame read failed.")
                    break

                processed_frame = self.process_frame(frame)
                if processed_frame is None:
                    continue
                cv2.imshow("VisionX - Computer Vision Foundation", processed_frame)
                key = cv2.waitKey(1) & 0xFF
                if key in (ord("q"), 27):
                    break
        finally:
            self.close()

    def close(self) -> None:
        """Release webcam, MediaPipe, and OpenCV windows."""
        if self.capture is not None:
            self.capture.release()
            self.capture = None
        self.hand_tracker.close()
        cv2.destroyAllWindows()
        print("[VisionX] Webcam and hand tracker released.")
