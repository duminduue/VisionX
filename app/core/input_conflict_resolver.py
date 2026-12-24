"""Resolve competing unified input events deterministically."""

from __future__ import annotations

from app.core.input_priority import InputPriority
from app.core.unified_input import InputAction, UnifiedInput


class InputConflictResolver:
    """Choose one event from a batch using priority and basic conflict rules."""

    CURSOR_ACTIONS = {InputAction.MOVE_CURSOR}
    CLICK_ACTIONS = {
        InputAction.LEFT_CLICK,
        InputAction.RIGHT_CLICK,
        InputAction.DOUBLE_CLICK,
    }

    def resolve(self, events: list[UnifiedInput]) -> UnifiedInput | None:
        if not events:
            return None

        safety = [
            event for event in events
            if event.action in InputPriority.SAFETY_ACTIONS
        ]
        if safety:
            return InputPriority.choose(safety)

        actionable = [event for event in events if event.is_actionable]
        if not actionable:
            return None

        # Avoid competing cursor movements in the same cycle by choosing one.
        cursor_events = [event for event in actionable if event.action in self.CURSOR_ACTIONS]
        if cursor_events:
            return InputPriority.choose(cursor_events)

        # Click/scroll/key commands are discrete; priority selects the winner.
        return InputPriority.choose(actionable)

    def has_conflict(self, events: list[UnifiedInput]) -> bool:
        if len(events) < 2:
            return False
        actions = [event.action for event in events if event.is_actionable]
        return len(actions) > 1 or len(actions) != len(events)
