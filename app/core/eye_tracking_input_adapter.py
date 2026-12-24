"""Adapt eye-tracking outputs to VisionX unified input events."""

from __future__ import annotations

from app.core.unified_input import InputAction, InputSource, UnifiedInput


class EyeTrackingInputAdapter:
    """Convert gaze actions and screen coordinates into normalized events."""

    _ACTIONS = {
        "gaze_move": InputAction.MOVE_CURSOR,
        "move": InputAction.MOVE_CURSOR,
        "move_cursor": InputAction.MOVE_CURSOR,
        "dwell_click": InputAction.LEFT_CLICK,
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
        gaze_action: str,
        confidence: float = 1.0,
        screen_x: int | float | None = None,
        screen_y: int | float | None = None,
        payload: dict | None = None,
        timestamp: float | None = None,
    ) -> UnifiedInput:
        label = gaze_action.strip().lower() if gaze_action else ""
        action = self._ACTIONS.get(label)
        if action is None:
            raise ValueError(f"Unsupported gaze action: {gaze_action}")

        data = dict(payload or {})
        if screen_x is not None:
            data["x"] = screen_x
        if screen_y is not None:
            data["y"] = screen_y

        kwargs = {
            "source": InputSource.EYE_TRACKING,
            "action": action,
            "confidence": confidence,
            "payload": data,
        }
        if timestamp is not None:
            kwargs["timestamp"] = timestamp
        return UnifiedInput(**kwargs)
