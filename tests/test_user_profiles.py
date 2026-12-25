"""Tests for VisionX user profile management."""

import pytest
from app.ai.user_profiles import UserProfileManager


@pytest.fixture
def manager():
    return UserProfileManager()


def test_create_and_retrieve_profile(manager):
    profile = manager.create_profile("u1", "Dumy")
    assert manager.get_profile("u1") == profile
    assert profile.display_name == "Dumy"


def test_rejects_empty_user_id(manager):
    with pytest.raises(ValueError):
        manager.create_profile(" ")


def test_rejects_duplicate_profile(manager):
    manager.create_profile("u1")
    with pytest.raises(ValueError):
        manager.create_profile("u1")


def test_unknown_profile_returns_none(manager):
    assert manager.get_profile("missing") is None


def test_update_preference(manager):
    manager.create_profile("u1")
    manager.update_preference("u1", "cursor_speed", 1.4)
    assert manager.get_profile("u1").preferences["cursor_speed"] == 1.4


def test_rejects_empty_preference_name(manager):
    manager.create_profile("u1")
    with pytest.raises(ValueError):
        manager.update_preference("u1", " ", True)


def test_preference_requires_existing_profile(manager):
    with pytest.raises(KeyError):
        manager.update_preference("missing", "theme", "dark")


def test_profiles_keep_preferences_isolated(manager):
    manager.create_profile("u1")
    manager.create_profile("u2")
    manager.update_preference("u1", "theme", "dark")
    assert manager.get_profile("u2").preferences == {}


def test_delete_profile(manager):
    manager.create_profile("u1")
    assert manager.delete_profile("u1") is True
    assert manager.get_profile("u1") is None


def test_delete_missing_profile_returns_false(manager):
    assert manager.delete_profile("missing") is False


def test_list_profile_ids(manager):
    manager.create_profile("u1")
    manager.create_profile("u2")
    assert manager.list_profiles() == ("u1", "u2")
