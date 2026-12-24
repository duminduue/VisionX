"""Adapt facial/head tracking outputs to VisionX unified input events."""

from __future__ import annotations

from app.core.unified_input import InputAction, InputSource, UnifiedInput


class FacialTrackingInputAdapter:
    """Translate face/head tracking signals into normalized input events."""

    _ACTIONS = {
        "head_move": InputAction.MOVE_CURSOR,
        "move": InputAction.MOVE_CURSOR,
        "move_cursor": InputAction.MOVE_CURSOR,
        "left_click": InputAction.LEFT_CLICK,
        "right_click": InputAction.RIGHT_CLICK,
        "scroll": InputAction.SCROLL,
        "pause": InputAction.PAUSE,
        "resume": InputAction.RESUME,
        "stop": InputAction.STOP,
        "none": InputAction.NONE,
    }

    def adapt(
        self,
        tracking_action: str,
        confidence: float = 1.0,
        head_x: int | float | None = None,
        head_y: int | float | None = None,
        payload: dict | None = None,
        timestamp: float | None = None,
    ) -> UnifiedInput:
        label = tracking_action.strip().lower() if tracking_action else ""
        action = self._ACTIONS.get(label)
        if action is None:
            raise ValueError(f"Unsupported facial tracking action: {tracking_action}")

        data = dict(payload or {})
        if head_x is not None:
            data["head_x"] = head_x
        if head_y is not None:
            data["head_y"] = head_y

        kwargs = {
            "source": InputSource.FACIAL_TRACKING,
            "action": action,
            "confidence": confidence,
            "payload": data,
        }
        if timestamp is not None:
            kwargs["timestamp"] = timestamp
        return UnifiedInput(**kwargs)
