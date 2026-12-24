"""Adapt voice command outputs to VisionX unified input events."""

from __future__ import annotations

from app.core.unified_input import InputAction, InputSource, UnifiedInput


class VoiceInputAdapter:
    """Translate normalized voice intents into unified events."""

    _ACTIONS = {
        "move_cursor": InputAction.MOVE_CURSOR,
        "left_click": InputAction.LEFT_CLICK,
        "right_click": InputAction.RIGHT_CLICK,
        "double_click": InputAction.DOUBLE_CLICK,
        "scroll": InputAction.SCROLL,
        "key_command": InputAction.KEY_COMMAND,
        "mode_control": InputAction.MODE_CONTROL,
        "pause": InputAction.PAUSE,
        "resume": InputAction.RESUME,
        "stop": InputAction.STOP,
        "none": InputAction.NONE,
    }

    def adapt(
        self,
        intent: str,
        confidence: float = 1.0,
        payload: dict | None = None,
        timestamp: float | None = None,
        command_id: str | None = None,
    ) -> UnifiedInput:
        label = intent.strip().lower() if intent else ""
        action = self._ACTIONS.get(label)
        if action is None:
            raise ValueError(f"Unsupported voice intent: {intent}")

        kwargs = {
            "source": InputSource.VOICE,
            "action": action,
            "confidence": confidence,
            "payload": dict(payload or {}),
        }
        if timestamp is not None:
            kwargs["timestamp"] = timestamp
        if command_id is not None:
            kwargs["command_id"] = command_id
        return UnifiedInput(**kwargs)
