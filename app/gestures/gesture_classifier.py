"""Classify basic hand poses from MediaPipe-style landmark coordinates."""

from __future__ import annotations

from collections.abc import Sequence


class GestureClassifier:
    """Rule-based pose classifier using normalized landmark positions.

    Expected input: 21 (x, y) points in MediaPipe hand landmark order.
    """

    def classify(self, landmarks: Sequence[Sequence[float]]) -> str:
        if len(landmarks) != 21:
            raise ValueError("Expected exactly 21 hand landmarks.")

        points = [(float(point[0]), float(point[1])) for point in landmarks]
        wrist = points[0]

        # For fingers, tip is above its middle joint when extended.
        finger_pairs = ((8, 6), (12, 10), (16, 14), (20, 18))
        extended = [points[tip][1] < points[joint][1] for tip, joint in finger_pairs]

        thumb_extended = abs(points[4][0] - wrist[0]) > abs(points[3][0] - wrist[0])
        count = sum(extended) + int(thumb_extended)

        if count == 0:
            return "fist"
        if count == 5:
            return "open_palm"
        if extended[0] and not any(extended[1:]) and not thumb_extended:
            return "point"
        if extended[0] and extended[1] and not any(extended[2:]):
            return "two_fingers"
        if thumb_extended and not any(extended):
            return "thumbs_up"
        return "unknown"
