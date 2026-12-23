"""MediaPipe face detection and clear facial landmark visualization for VisionX."""

from __future__ import annotations

import cv2
import mediapipe as mp


class FaceTracker:
    """Detect a face and draw mesh, contours, and refined eye landmarks."""

    def __init__(self, max_faces: int = 1, detection_confidence: float = 0.6) -> None:
        self.mp_face_mesh = mp.solutions.face_mesh
        self.drawer = mp.solutions.drawing_utils
        self.styles = mp.solutions.drawing_styles
        self.detector = self.mp_face_mesh.FaceMesh(
            static_image_mode=False,
            max_num_faces=max_faces,
            refine_landmarks=True,
            min_detection_confidence=detection_confidence,
            min_tracking_confidence=0.6,
        )

    def process(self, frame):
        """Detect facial landmarks and visualize mesh and face outline."""
        if frame is None:
            return frame, None

        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.detector.process(rgb_frame)

        if results.multi_face_landmarks:
            for face_landmarks in results.multi_face_landmarks:
                self.drawer.draw_landmarks(
                    image=frame,
                    landmark_list=face_landmarks,
                    connections=self.mp_face_mesh.FACEMESH_TESSELATION,
                    landmark_drawing_spec=None,
                    connection_drawing_spec=self.styles.get_default_face_mesh_tesselation_style(),
                )
                self.drawer.draw_landmarks(
                    image=frame,
                    landmark_list=face_landmarks,
                    connections=self.mp_face_mesh.FACEMESH_CONTOURS,
                    landmark_drawing_spec=None,
                    connection_drawing_spec=self.styles.get_default_face_mesh_contours_style(),
                )
                self.drawer.draw_landmarks(
                    image=frame,
                    landmark_list=face_landmarks,
                    connections=self.mp_face_mesh.FACEMESH_IRISES,
                    landmark_drawing_spec=None,
                    connection_drawing_spec=self.styles.get_default_face_mesh_iris_connections_style(),
                )
        return frame, results

    def close(self) -> None:
        """Release MediaPipe resources."""
        self.detector.close()
