"""MediaPipe hand detection and clear landmark visualization for VisionX."""

from __future__ import annotations

import cv2
import mediapipe as mp


class HandTracker:
    """Detect hands and render colored connections and fingertip markers."""

    TIP_IDS = (4, 8, 12, 16, 20)

    def __init__(
        self,
        max_hands: int = 2,
        detection_confidence: float = 0.6,
        tracking_confidence: float = 0.6,
    ) -> None:
        self.mp_hands = mp.solutions.hands
        self.drawer = mp.solutions.drawing_utils
        self.detector = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=max_hands,
            min_detection_confidence=detection_confidence,
            min_tracking_confidence=tracking_confidence,
        )
        self.landmark_style = self.drawer.DrawingSpec(
            color=(255, 220, 0), thickness=2, circle_radius=3
        )
        self.connection_style = self.drawer.DrawingSpec(
            color=(80, 220, 80), thickness=2, circle_radius=2
        )

    def process(self, frame):
        """Detect hands, draw a colored skeleton and emphasize fingertips."""
        if frame is None:
            return frame, None

        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.detector.process(rgb_frame)

        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                self.drawer.draw_landmarks(
                    image=frame,
                    landmark_list=hand_landmarks,
                    connections=self.mp_hands.HAND_CONNECTIONS,
                    landmark_drawing_spec=self.landmark_style,
                    connection_drawing_spec=self.connection_style,
                )
                height, width = frame.shape[:2]
                for tip_id in self.TIP_IDS:
                    point = hand_landmarks.landmark[tip_id]
                    x, y = int(point.x * width), int(point.y * height)
                    cv2.circle(frame, (x, y), 7, (0, 0, 255), -1, cv2.LINE_AA)
                    cv2.circle(frame, (x, y), 10, (255, 255, 255), 2, cv2.LINE_AA)
        return frame, results

    def close(self) -> None:
        """Release MediaPipe resources."""
        self.detector.close()
