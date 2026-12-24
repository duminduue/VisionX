"""Tests for intelligent interaction mode switching."""

import pytest

from app.core.intelligent_mode_switcher import IntelligentModeSwitcher
from app.core.interaction_mode_manager import InteractionMode, InteractionModeManager


def test_switches_when_candidate_confidence_meets_threshold():
    manager = InteractionModeManager()
    switcher = IntelligentModeSwitcher(manager, 0.7)

    assert switcher.switch("voice", 0.7)
    assert manager.current_mode is InteractionMode.VOICE


def test_rejects_low_confidence_candidate():
    manager = InteractionModeManager()
    switcher = IntelligentModeSwitcher(manager, 0.7)

    assert not switcher.switch("eye_tracking", 0.69)
    assert manager.current_mode is InteractionMode.GESTURE


def test_rejects_unavailable_candidate():
    manager = InteractionModeManager()
    switcher = IntelligentModeSwitcher(manager)

    assert not switcher.switch("voice", 0.95, available=False)
    assert manager.current_mode is InteractionMode.GESTURE


@pytest.mark.parametrize(
    ("name", "mode"),
    [
        ("gesture", InteractionMode.GESTURE),
        ("eye_tracking", InteractionMode.EYE_TRACKING),
        ("voice", InteractionMode.VOICE),
        ("facial_tracking", InteractionMode.FACIAL_TRACKING),
        ("multimodal", InteractionMode.MULTIMODAL),
    ],
)
def test_switches_supported_modes(name, mode):
    manager = InteractionModeManager()
    assert IntelligentModeSwitcher(manager).switch(name, 0.9)
    assert manager.current_mode is mode


def test_unknown_candidate_is_rejected():
    assert not IntelligentModeSwitcher(InteractionModeManager()).switch("unknown", 0.99)


def test_switch_to_best_selects_highest_confidence_available_mode():
    manager = InteractionModeManager()
    switcher = IntelligentModeSwitcher(manager, 0.6)

    assert switcher.switch_to_best(
        {"gesture": 0.75, "voice": 0.93, "eye_tracking": 0.8},
        {"gesture", "voice", "eye_tracking"},
    )
    assert manager.current_mode is InteractionMode.VOICE


def test_switch_to_best_ignores_unavailable_and_low_confidence_modes():
    manager = InteractionModeManager()
    switcher = IntelligentModeSwitcher(manager, 0.7)

    assert not switcher.switch_to_best(
        {"voice": 0.99, "eye_tracking": 0.4},
        {"gesture", "eye_tracking"},
    )
    assert manager.current_mode is InteractionMode.GESTURE


@pytest.mark.parametrize("threshold", [-0.1, 1.1])
def test_invalid_confidence_threshold_is_rejected(threshold):
    with pytest.raises(ValueError):
        IntelligentModeSwitcher(InteractionModeManager(), threshold)
