"""Tests for VisionX interaction mode management."""

import pytest

from app.core.interaction_mode_manager import InteractionMode, InteractionModeManager


def test_starts_in_gesture_mode_by_default():
    manager = InteractionModeManager()

    assert manager.current_mode is InteractionMode.GESTURE
    assert not manager.is_paused


@pytest.mark.parametrize("mode", list(InteractionMode))
def test_can_set_each_mode(mode):
    manager = InteractionModeManager()

    assert manager.set_mode(mode) is mode


def test_pause_remembers_previous_mode_and_resume_restores_it():
    manager = InteractionModeManager(InteractionMode.EYE_TRACKING)

    manager.pause()
    assert manager.current_mode is InteractionMode.PAUSED
    assert manager.is_paused

    manager.resume()
    assert manager.current_mode is InteractionMode.EYE_TRACKING
    assert not manager.is_paused


def test_repeated_pause_and_resume_are_safe():
    manager = InteractionModeManager(InteractionMode.VOICE)

    manager.pause()
    manager.pause()
    manager.resume()
    manager.resume()

    assert manager.current_mode is InteractionMode.VOICE


def test_paused_mode_disables_all_sources():
    manager = InteractionModeManager()
    manager.pause()

    for source in ("gesture", "eye_tracking", "voice", "facial_tracking"):
        assert not manager.is_source_enabled(source)


def test_multimodal_mode_enables_all_supported_sources():
    manager = InteractionModeManager(InteractionMode.MULTIMODAL)

    for source in ("gesture", "eye_tracking", "voice", "facial_tracking"):
        assert manager.is_source_enabled(source)
    assert not manager.is_source_enabled("keyboard")


def test_single_mode_only_enables_matching_source():
    manager = InteractionModeManager(InteractionMode.VOICE)

    assert manager.is_source_enabled("voice")
    assert not manager.is_source_enabled("gesture")


def test_rejects_invalid_mode():
    with pytest.raises(ValueError):
        InteractionModeManager("invalid")


def test_rejects_invalid_mode_change():
    manager = InteractionModeManager()

    with pytest.raises(ValueError):
        manager.set_mode("voice")
