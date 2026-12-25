"""Tests for unified command event dispatch."""

import pytest

from app.core.unified_command_executor import UnifiedCommandExecutor
from app.core.unified_input import InputAction, InputSource, UnifiedInput


def make_event(action=InputAction.LEFT_CLICK):
    return UnifiedInput(
        source=InputSource.VOICE,
        action=action,
        confidence=0.9,
        payload={"test": True},
    )


def test_executes_registered_handler_and_returns_result():
    executor = UnifiedCommandExecutor()
    executor.register(InputAction.LEFT_CLICK, lambda event: "clicked")

    assert executor.execute(make_event()) == "clicked"


def test_handler_receives_original_event():
    executor = UnifiedCommandExecutor()
    received = []
    executor.register(InputAction.LEFT_CLICK, received.append)
    event = make_event()

    executor.execute(event)

    assert received == [event]


def test_unregistered_action_returns_none():
    assert UnifiedCommandExecutor().execute(make_event()) is None


def test_none_action_is_not_dispatched():
    executor = UnifiedCommandExecutor()
    calls = []
    executor.register(InputAction.NONE, calls.append)

    assert executor.execute(make_event(InputAction.NONE)) is None
    assert calls == []


def test_register_replaces_existing_handler():
    executor = UnifiedCommandExecutor()
    executor.register(InputAction.LEFT_CLICK, lambda event: "first")
    executor.register(InputAction.LEFT_CLICK, lambda event: "second")

    assert executor.execute(make_event()) == "second"


def test_unregister_removes_handler():
    executor = UnifiedCommandExecutor()
    executor.register(InputAction.LEFT_CLICK, lambda event: "done")

    assert executor.unregister(InputAction.LEFT_CLICK)
    assert not executor.has_handler(InputAction.LEFT_CLICK)
    assert executor.execute(make_event()) is None


def test_unregister_missing_handler_returns_false():
    assert not UnifiedCommandExecutor().unregister(InputAction.LEFT_CLICK)


def test_rejects_invalid_action_registration():
    with pytest.raises(ValueError):
        UnifiedCommandExecutor().register("click", lambda event: None)


def test_rejects_non_callable_handler():
    with pytest.raises(ValueError):
        UnifiedCommandExecutor().register(InputAction.LEFT_CLICK, "not callable")


def test_rejects_non_unified_input_event():
    with pytest.raises(TypeError):
        UnifiedCommandExecutor().execute("left_click")
