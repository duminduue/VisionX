"""MediaPipe hand detection and landmark visualization for VisionX."""

from __future__ import annotations

import cv2
import mediapipe as mp


class HandTracker:
    """Detect hands in webcam frames and draw their landmarks."""

    def __init__(self, max_hands: int = 2, detection_confidence: float = 0.6,
                 tracking_confidence: float = 0.6) -> None:
        self.mp_hands = mp.solutions.hands
        self.drawer = mp.solutions.drawing_utils
        self.detector = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=max_hands,
            min_detection_confidence=detection_confidence,
            min_tracking_confidence=tracking_confidence,
        )

    def process(self, frame):
        """Detect hands, draw landmarks, and return frame plus results."""
        if frame is None:
            return frame, None
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        rgb_frame.flags.writeable = False
        results = self.detector.process(rgb_frame)
        rgb_frame.flags.writeable = True

        if results.multi_hand_landmarks:
            for landmarks in results.multi_hand_landmarks:
                self.drawer.draw_landmarks(
                    frame, landmarks, self.mp_hands.HAND_CONNECTIONS
                )
        return frame, results

    def close(self) -> None:
        """Release MediaPipe resources."""
        self.detector.close()
