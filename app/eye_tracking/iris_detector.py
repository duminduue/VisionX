"""Extract refined iris landmarks from MediaPipe Face Mesh results."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


# MediaPipe Face Mesh refined landmark indices: four points per iris.
LEFT_IRIS_INDICES = (474, 475, 476, 477)
RIGHT_IRIS_INDICES = (469, 470, 471, 472)


@dataclass(frozen=True)
class IrisPosition:
    """Normalized iris center and its landmark points."""

    center_x: float
    center_y: float
    points: tuple[tuple[float, float, float], ...]


@dataclass(frozen=True)
class IrisDetection:
    """Left and right iris positions, or None when no face is detected."""

    left: IrisPosition | None
    right: IrisPosition | None


class IrisDetector:
    """Read iris coordinates from a Face Mesh result with refined landmarks."""

    @staticmethod
    def _extract(landmarks: Any, indices: tuple[int, ...]) -> IrisPosition:
        points = tuple(
            (float(landmarks[index].x), float(landmarks[index].y), float(landmarks[index].z))
            for index in indices
        )
        return IrisPosition(
            center_x=sum(point[0] for point in points) / len(points),
            center_y=sum(point[1] for point in points) / len(points),
            points=points,
        )

    def detect(self, results: Any) -> IrisDetection:
        """Return normalized iris centers from a MediaPipe Face Mesh result."""
        faces = getattr(results, "multi_face_landmarks", None)
        if not faces:
            return IrisDetection(left=None, right=None)

        landmarks = faces[0].landmark
        required_index = max(LEFT_IRIS_INDICES + RIGHT_IRIS_INDICES)
        if len(landmarks) <= required_index:
            return IrisDetection(left=None, right=None)

        return IrisDetection(
            left=self._extract(landmarks, LEFT_IRIS_INDICES),
            right=self._extract(landmarks, RIGHT_IRIS_INDICES),
        )
