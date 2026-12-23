"""Control gesture and eye-tracking modes through validated voice intents."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable


@dataclass(frozen=True)
class TrackingModeResult:
    success: bool
    mode: str | None = None
    enabled: bool | None = None
    message: str = ""


class TrackingModeController:
    """Dispatch explicit on/off intents to injected tracking mode callbacks."""

    def __init__(
        self,
        gesture_enable: Callable[[], object] | None = None,
        gesture_disable: Callable[[], object] | None = None,
        eye_enable: Callable[[], object] | None = None,
        eye_disable: Callable[[], object] | None = None,
    ) -> None:
        self._actions = {
            ("gesture", True): gesture_enable,
            ("gesture", False): gesture_disable,
            ("eye_tracking", True): eye_enable,
            ("eye_tracking", False): eye_disable,
        }

    def set_mode(self, mode: str, enabled: bool) -> TrackingModeResult:
        normalized = mode.strip().lower() if mode else ""
        if normalized not in {"gesture", "eye_tracking"}:
            return TrackingModeResult(False, message="Mode must be 'gesture' or 'eye_tracking'.")

        callback = self._actions[(normalized, bool(enabled))]
        if callback is None:
            return TrackingModeResult(
                False, mode=normalized, enabled=bool(enabled),
                message=f"No handler configured for {normalized} {'on' if enabled else 'off'}.",
            )

        try:
            callback()
        except (RuntimeError, OSError) as exc:
            return TrackingModeResult(
                False, mode=normalized, enabled=bool(enabled),
                message=f"Could not set {normalized} mode: {exc}",
            )

        state = "enabled" if enabled else "disabled"
        return TrackingModeResult(
            True, mode=normalized, enabled=bool(enabled),
            message=f"{normalized.replace('_', ' ').title()} mode {state}.",
        )

    def handle_intent(self, intent: str) -> TrackingModeResult:
        mapping = {
            "gesture_on": ("gesture", True),
            "gesture_off": ("gesture", False),
            "eye_tracking_on": ("eye_tracking", True),
            "eye_tracking_off": ("eye_tracking", False),
        }
        action = mapping.get(intent)
        if action is None:
            return TrackingModeResult(False, message=f"Unsupported tracking intent: {intent}")
        return self.set_mode(*action)
