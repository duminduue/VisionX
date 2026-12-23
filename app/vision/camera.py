"""Robust webcam capture and real-time processing for VisionX."""

from __future__ import annotations

from typing import Optional

import cv2

from app.vision.frame_processor import FrameProcessor
from app.vision.fps_monitor import FPSMonitor
from app.vision.hand_tracker import HandTracker
from app.vision.face_tracker import FaceTracker


class Camera:
    """Open a webcam, process frames, and report camera errors safely."""

    SUPPORTED_RESOLUTIONS = {"720p": (1280, 720), "480p": (854, 480), "360p": (640, 360)}

    def __init__(self, camera_index: int = 0, width: int = 1280, height: int = 720) -> None:
        self.camera_index = camera_index
        self.width = width
        self.height = height
        self.capture: Optional[cv2.VideoCapture] = None
        self.processor = FrameProcessor(mirror=True)
        self.fps_monitor = FPSMonitor()
        self.hand_tracker: Optional[HandTracker] = None
        self.face_tracker: Optional[FaceTracker] = None
        self.fps = 0.0

    @classmethod
    def from_resolution(cls, resolution: str = "720p", camera_index: int = 0) -> "Camera":
        if resolution not in cls.SUPPORTED_RESOLUTIONS:
            choices = ", ".join(cls.SUPPORTED_RESOLUTIONS)
            raise ValueError(f"Unsupported resolution '{resolution}'. Choose: {choices}")
        width, height = cls.SUPPORTED_RESOLUTIONS[resolution]
        return cls(camera_index=camera_index, width=width, height=height)

    def open(self) -> bool:
        """Open camera, verify first frame, and initialize trackers only on success."""
        try:
            self.capture = cv2.VideoCapture(self.camera_index, cv2.CAP_DSHOW)
            if not self.capture.isOpened():
                self.capture.release()
                self.capture = cv2.VideoCapture(self.camera_index)

            if self.capture is None or not self.capture.isOpened():
                self._report_error(
                    f"Could not open camera index {self.camera_index}. "
                    "Check connection, permissions, and whether another app is using it."
                )
                self.close()
                return False

            self.capture.set(cv2.CAP_PROP_FRAME_WIDTH, self.width)
            self.capture.set(cv2.CAP_PROP_FRAME_HEIGHT, self.height)
            actual_width = int(self.capture.get(cv2.CAP_PROP_FRAME_WIDTH))
            actual_height = int(self.capture.get(cv2.CAP_PROP_FRAME_HEIGHT))
            if actual_width <= 0 or actual_height <= 0:
                self._report_error("Camera returned an invalid resolution.")
                self.close()
                return False

            # Verify that the camera can actually deliver a frame before creating
            # the OpenCV display window. Busy or privacy-blocked cameras often fail here.
            success, first_frame = self.capture.read()
            if not success or first_frame is None or first_frame.size == 0:
                self._report_error(
                    "Camera opened but no video frame is available. "
                    "It may be busy in another app or blocked by privacy settings. "
                    "Close other camera apps and check Windows camera permissions."
                )
                self.close()
                return False

            self.hand_tracker = HandTracker()
            self.face_tracker = FaceTracker()
            self.fps_monitor.reset()
            print(
                f"[VisionX] Webcam initialized. Requested: {self.width}x{self.height}; "
                f"actual: {actual_width}x{actual_height}."
            )
            print("[VisionX] First camera frame verified. Hand/face trackers ready.")
            return True
        except (cv2.error, RuntimeError, OSError) as error:
            self._report_error(f"Camera initialization failed: {error}")
            self.close()
            return False

    @staticmethod
    def _report_error(message: str) -> None:
        print(f"[VisionX] CAMERA ERROR: {message}")

    def process_frame(self, frame):
        """Process one frame; safely return None for missing or invalid frames."""
        if frame is None:
            self._report_error("Received an empty frame.")
            return None

        try:
            frame = self.processor.process(frame)
            if frame is None:
                return None

            hand_results = None
            face_results = None
            if self.hand_tracker is not None:
                frame, hand_results = self.hand_tracker.process(frame)
            if self.face_tracker is not None:
                frame, face_results = self.face_tracker.process(frame)

            self.fps = self.fps_monitor.update()
            hand_count = (
                len(hand_results.multi_hand_landmarks)
                if hand_results and hand_results.multi_hand_landmarks
                else 0
            )
            face_count = (
                len(face_results.multi_face_landmarks)
                if face_results and face_results.multi_face_landmarks
                else 0
            )
            cv2.putText(
                frame,
                f"VisionX | FPS: {self.fps:.1f} | {frame.shape[1]}x{frame.shape[0]} "
                f"| Hands: {hand_count} | Faces: {face_count}",
                (15, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.65,
                (0, 255, 0),
                2,
                cv2.LINE_AA,
            )
            return frame
        except (cv2.error, RuntimeError, AttributeError, ValueError) as error:
            self._report_error(f"Frame processing failed: {error}")
            return None

    def run(self) -> None:
        """Run live camera loop; do not create a window until a valid frame exists."""
        if not self.open():
            return

        print("[VisionX] Live camera + hand/face tracking running. Press Q or Esc to exit.")
        try:
            while self.capture is not None and self.capture.isOpened():
                success, frame = self.capture.read()
                if not success or frame is None or frame.size == 0:
                    self._report_error("Camera frame read failed. Stopping live feed.")
                    break

                processed_frame = self.process_frame(frame)
                if processed_frame is None:
                    self._report_error("Frame processing returned no image. Stopping live feed.")
                    break

                try:
                    cv2.imshow("VisionX - Computer Vision Foundation", processed_frame)
                    key = cv2.waitKey(1) & 0xFF
                except cv2.error as error:
                    self._report_error(f"Display window failed: {error}")
                    break

                if key in (ord("q"), 27):
                    break
        except KeyboardInterrupt:
            print("[VisionX] Camera interrupted by user.")
        except (cv2.error, RuntimeError, OSError) as error:
            self._report_error(f"Unexpected camera runtime error: {error}")
        finally:
            self.close()

    def close(self) -> None:
        """Release camera and tracking resources, tolerating partial startup."""
        if self.capture is not None:
            try:
                self.capture.release()
            except cv2.error as error:
                self._report_error(f"Camera release warning: {error}")
            self.capture = None

        for tracker_name in ("hand_tracker", "face_tracker"):
            tracker = getattr(self, tracker_name, None)
            if tracker is not None:
                try:
                    tracker.close()
                except (cv2.error, RuntimeError) as error:
                    self._report_error(f"{tracker_name} cleanup warning: {error}")
                setattr(self, tracker_name, None)

        try:
            cv2.destroyAllWindows()
        except cv2.error as error:
            self._report_error(f"Window cleanup warning: {error}")
        print("[VisionX] Camera and trackers released.")
