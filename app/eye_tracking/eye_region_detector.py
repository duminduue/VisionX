"""Locate eye regions from refined MediaPipe Face Mesh landmarks."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


# Face Mesh eye corner / eyelid landmark indices.
LEFT_EYE_INDICES = (362, 385, 387, 263, 373, 380)
RIGHT_EYE_INDICES = (33, 160, 158, 133, 153, 144)


@dataclass(frozen=True)
class EyeRegion:
    """Normalized bounding box and selected landmarks for one eye."""

    x_min: float
    y_min: float
    x_max: float
    y_max: float
    points: tuple[tuple[float, float], ...]

    @property
    def width(self) -> float:
        return self.x_max - self.x_min

    @property
    def height(self) -> float:
        return self.y_max - self.y_min


@dataclass(frozen=True)
class EyeRegions:
    """Detected eye regions; both are None when face landmarks are absent."""

    left: EyeRegion | None
    right: EyeRegion | None


class EyeRegionDetector:
    """Create normalized eye bounding boxes from Face Mesh results."""

    @staticmethod
    def _region(landmarks: Any, indices: tuple[int, ...]) -> EyeRegion:
        points = tuple((float(landmarks[i].x), float(landmarks[i].y)) for i in indices)
        xs = [point[0] for point in points]
        ys = [point[1] for point in points]
        return EyeRegion(min(xs), min(ys), max(xs), max(ys), points)

    def detect(self, results: Any) -> EyeRegions:
        """Extract left and right eye boxes; return empty regions if unavailable."""
        faces = getattr(results, "multi_face_landmarks", None)
        if not faces:
            return EyeRegions(left=None, right=None)
        landmarks = faces[0].landmark
        if len(landmarks) <= max(LEFT_EYE_INDICES + RIGHT_EYE_INDICES):
            return EyeRegions(left=None, right=None)
        return EyeRegions(
            left=self._region(landmarks, LEFT_EYE_INDICES),
            right=self._region(landmarks, RIGHT_EYE_INDICES),
        )
