"""Execute approved unified input events through registered command handlers."""

from __future__ import annotations

from collections.abc import Callable

from app.core.unified_input import InputAction, UnifiedInput


CommandHandler = Callable[[UnifiedInput], object]


class UnifiedCommandExecutor:
    """Dispatch unified events to action handlers with safe validation."""

    def __init__(self, handlers: dict[InputAction, CommandHandler] | None = None) -> None:
        self._handlers: dict[InputAction, CommandHandler] = dict(handlers or {})

    def register(self, action: InputAction, handler: CommandHandler) -> None:
        if not isinstance(action, InputAction):
            raise ValueError("action must be an InputAction")
        if not callable(handler):
            raise ValueError("handler must be callable")
        self._handlers[action] = handler

    def unregister(self, action: InputAction) -> bool:
        return self._handlers.pop(action, None) is not None

    def has_handler(self, action: InputAction) -> bool:
        return action in self._handlers

    def execute(self, event: UnifiedInput) -> object | None:
        if not isinstance(event, UnifiedInput):
            raise TypeError("event must be a UnifiedInput")
        if not event.is_actionable:
            return None
        handler = self._handlers.get(event.action)
        if handler is None:
            return None
        return handler(event)
