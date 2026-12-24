"""Adapt Phase 03 gesture outputs to VisionX unified input events."""

from __future__ import annotations

from app.core.unified_input import InputAction, InputSource, UnifiedInput


class GestureInputAdapter:
    """Convert gesture labels and optional data into normalized events."""

    _ACTIONS = {
        "move": InputAction.MOVE_CURSOR,
        "move_cursor": InputAction.MOVE_CURSOR,
        "left_click": InputAction.LEFT_CLICK,
        "right_click": InputAction.RIGHT_CLICK,
        "double_click": InputAction.DOUBLE_CLICK,
        "scroll": InputAction.SCROLL,
        "pause": InputAction.PAUSE,
        "resume": InputAction.RESUME,
        "stop": InputAction.STOP,
        "none": InputAction.NONE,
    }

    def adapt(
        self,
        gesture: str,
        confidence: float = 1.0,
        payload: dict | None = None,
        timestamp: float | None = None,
    ) -> UnifiedInput:
        label = gesture.strip().lower() if gesture else ""
        action = self._ACTIONS.get(label)
        if action is None:
            raise ValueError(f"Unsupported gesture action: {gesture}")
        kwargs = {
            "source": InputSource.GESTURE,
            "action": action,
            "confidence": confidence,
            "payload": payload or {},
        }
        if timestamp is not None:
            kwargs["timestamp"] = timestamp
        return UnifiedInput(**kwargs)
