"""Hardware-independent diagnostics for hand tracking output."""

from __future__ import annotations


class HandTrackingDiagnostics:
    def __init__(self, min_landmarks=21, max_missing_frames=5):
        self.min_landmarks = int(min_landmarks)
        self.max_missing_frames = int(max_missing_frames)
        if self.min_landmarks < 1 or self.max_missing_frames < 0:
            raise ValueError("landmark count must be positive and missing-frame limit nonnegative")
        self.missing_frames = 0

    def evaluate(self, landmarks):
        if landmarks is None:
            self.missing_frames += 1
            return {"detected": False, "valid": False, "landmark_count": 0,
                    "missing_frames": self.missing_frames,
                    "tracking_lost": self.missing_frames > self.max_missing_frames}
        try:
            count = len(landmarks)
        except TypeError:
            count = 0
        valid = count >= self.min_landmarks
        if valid:
            self.missing_frames = 0
        else:
            self.missing_frames += 1
        return {"detected": count > 0, "valid": valid, "landmark_count": count,
                "missing_frames": self.missing_frames,
                "tracking_lost": self.missing_frames > self.max_missing_frames}


def create_hand_tracking_diagnostics(**kwargs):
    return HandTrackingDiagnostics(**kwargs)
