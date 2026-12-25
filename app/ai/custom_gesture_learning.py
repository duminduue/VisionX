"""Custom gesture learning storage and simple template matching for VisionX."""

from __future__ import annotations

from dataclasses import dataclass
import math


@dataclass(frozen=True)
class GestureTemplate:
    name: str
    features: tuple[float, ...]


class CustomGestureLearner:
    """Learn named feature vectors and classify new vectors by nearest template."""

    def __init__(self):
        self._templates: dict[str, GestureTemplate] = {}

    def learn(self, name: str, features) -> GestureTemplate:
        name = str(name).strip()
        vector = tuple(float(value) for value in features)
        if not name:
            raise ValueError("gesture name cannot be empty")
        if not vector:
            raise ValueError("features cannot be empty")
        if not all(math.isfinite(value) for value in vector):
            raise ValueError("features must be finite numbers")
        self._templates[name] = GestureTemplate(name, vector)
        return self._templates[name]

    def classify(self, features, max_distance=0.35):
        vector = tuple(float(value) for value in features)
        if not vector or not math.isfinite(max_distance) or max_distance < 0:
            return None
        candidates = []
        for template in self._templates.values():
            if len(template.features) != len(vector):
                continue
            distance = math.sqrt(sum((a - b) ** 2 for a, b in zip(template.features, vector)) / len(vector))
            candidates.append((distance, template.name))
        if not candidates:
            return None
        distance, name = min(candidates)
        return name if distance <= max_distance else None

    def names(self):
        return tuple(self._templates)


def create_custom_gesture_learner():
    return CustomGestureLearner()
