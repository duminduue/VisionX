"""Reusable frame processing pipeline for VisionX."""

from __future__ import annotations

import cv2


class FrameProcessor:
    """Apply common preparation steps to webcam frames."""

    def __init__(self, mirror: bool = True) -> None:
        self.mirror = mirror

    def process(self, frame):
        """Validate and prepare a frame for downstream vision modules.

        Returns a processed frame, or None when the input is invalid.
        """
        if frame is None or not hasattr(frame, "size") or frame.size == 0:
            return None

        processed = cv2.flip(frame, 1) if self.mirror else frame
        return processed
