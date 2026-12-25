"""Per-user customization for VisionX gesture recognition."""

from __future__ import annotations

from dataclasses import dataclass, field
import math


@dataclass
class GestureProfile:
    user_id: str
    gesture_actions: dict[str, str] = field(default_factory=dict)
    sensitivity: float = 1.0


class GesturePersonalization:
    """Keep gesture-to-action mappings and sensitivity per user profile."""

    def __init__(self):
        self._profiles: dict[str, GestureProfile] = {}

    def get_profile(self, user_id: str) -> GestureProfile:
        key = str(user_id).strip()
        if not key:
            raise ValueError("user_id cannot be empty")
        if key not in self._profiles:
            self._profiles[key] = GestureProfile(user_id=key)
        return self._profiles[key]

    def set_action(self, user_id: str, gesture: str, action: str) -> GestureProfile:
        gesture, action = str(gesture).strip(), str(action).strip()
        if not gesture or not action:
            raise ValueError("gesture and action cannot be empty")
        profile = self.get_profile(user_id)
        profile.gesture_actions[gesture] = action
        return profile

    def get_action(self, user_id: str, gesture: str):
        return self.get_profile(user_id).gesture_actions.get(str(gesture).strip())

    def set_sensitivity(self, user_id: str, value: float) -> GestureProfile:
        value = float(value)
        if not math.isfinite(value) or not 0.1 <= value <= 3.0:
            raise ValueError("sensitivity must be between 0.1 and 3.0")
        profile = self.get_profile(user_id)
        profile.sensitivity = value
        return profile

    def remove_action(self, user_id: str, gesture: str) -> bool:
        return self.get_profile(user_id).gesture_actions.pop(str(gesture).strip(), None) is not None


def create_gesture_personalization():
    return GesturePersonalization()
