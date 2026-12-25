"""Tests for per-user VisionX gesture personalization."""

import pytest
from app.ai.gesture_personalization import GesturePersonalization


@pytest.fixture
def manager():
    return GesturePersonalization()


def test_creates_profile_with_default_sensitivity(manager):
    assert manager.get_profile("alice").sensitivity == 1.0


def test_stores_custom_gesture_action(manager):
    manager.set_action("alice", "wave", "open_menu")
    assert manager.get_action("alice", "wave") == "open_menu"


def test_profiles_are_isolated(manager):
    manager.set_action("alice", "wave", "open_menu")
    assert manager.get_action("bob", "wave") is None


def test_updates_sensitivity(manager):
    assert manager.set_sensitivity("alice", 1.5).sensitivity == 1.5


def test_rejects_sensitivity_out_of_range(manager):
    with pytest.raises(ValueError):
        manager.set_sensitivity("alice", 3.1)


def test_rejects_non_finite_sensitivity(manager):
    with pytest.raises(ValueError):
        manager.set_sensitivity("alice", float("nan"))


def test_rejects_empty_user_id(manager):
    with pytest.raises(ValueError):
        manager.get_profile(" ")


def test_rejects_empty_gesture_or_action(manager):
    with pytest.raises(ValueError):
        manager.set_action("alice", "", "open_menu")
    with pytest.raises(ValueError):
        manager.set_action("alice", "wave", " ")


def test_removes_custom_action(manager):
    manager.set_action("alice", "wave", "open_menu")
    assert manager.remove_action("alice", "wave") is True
    assert manager.get_action("alice", "wave") is None


def test_remove_missing_action_returns_false(manager):
    assert manager.remove_action("alice", "wave") is False
