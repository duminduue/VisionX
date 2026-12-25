"""Lightweight in-memory user profiles for VisionX AI preferences."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class UserProfile:
    user_id: str
    display_name: str = ""
    preferences: dict[str, object] = field(default_factory=dict)
    custom_commands: dict[str, str] = field(default_factory=dict)


class UserProfileManager:
    def __init__(self):
        self._profiles: dict[str, UserProfile] = {}

    def create_profile(self, user_id: str, display_name: str = "") -> UserProfile:
        key = str(user_id).strip()
        if not key:
            raise ValueError("user_id cannot be empty")
        if key in self._profiles:
            raise ValueError("profile already exists")
        profile = UserProfile(key, str(display_name).strip())
        self._profiles[key] = profile
        return profile

    def get_profile(self, user_id: str) -> UserProfile | None:
        return self._profiles.get(str(user_id).strip())

    def update_preference(self, user_id: str, name: str, value: object) -> UserProfile:
        profile = self.get_profile(user_id)
        if profile is None:
            raise KeyError(f"profile not found: {user_id}")
        key = str(name).strip()
        if not key:
            raise ValueError("preference name cannot be empty")
        profile.preferences[key] = value
        return profile

    def delete_profile(self, user_id: str) -> bool:
        return self._profiles.pop(str(user_id).strip(), None) is not None

    def list_profiles(self) -> tuple[str, ...]:
        return tuple(self._profiles)


def create_user_profile_manager() -> UserProfileManager:
    return UserProfileManager()
