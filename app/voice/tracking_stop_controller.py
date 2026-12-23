"""Stop active VisionX tracking modes through a voice command."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable


@dataclass(frozen=True)
class TrackingStopResult:
    success: bool
    stopped_modes: tuple[str, ...] = ()
    message: str = ""


class TrackingStopController:
    """Call configured stop handlers for currently active tracking modes."""

    def __init__(
        self,
        gesture_is_active: Callable[[], bool] | None = None,
        gesture_stop: Callable[[], object] | None = None,
        eye_is_active: Callable[[], bool] | None = None,
        eye_stop: Callable[[], object] | None = None,
    ) -> None:
        self._gesture_is_active = gesture_is_active
        self._gesture_stop = gesture_stop
        self._eye_is_active = eye_is_active
        self._eye_stop = eye_stop

    def stop_tracking(self) -> TrackingStopResult:
        stopped: list[str] = []
        handlers = (
            ("gesture", self._gesture_is_active, self._gesture_stop),
            ("eye_tracking", self._eye_is_active, self._eye_stop),
        )

        try:
            for name, is_active, stop in handlers:
                if is_active is None:
                    continue
                active = is_active()
                if active and stop is not None:
                    stop()
                    stopped.append(name)
        except (RuntimeError, OSError) as exc:
            return TrackingStopResult(
                False, tuple(stopped), f"Failed while stopping tracking: {exc}"
            )

        if not stopped:
            return TrackingStopResult(
                True, message="No configured tracking mode is currently active."
            )

        labels = ", ".join(name.replace("_", " ") for name in stopped)
        return TrackingStopResult(
            True, tuple(stopped), f"Stopped tracking: {labels}."
        )

    def handle_intent(self, intent: str) -> TrackingStopResult:
        if intent.strip().lower() not in {"stop_tracking", "tracking_stop"}:
            return TrackingStopResult(
                False, message=f"Unsupported tracking intent: {intent}"
            )
        return self.stop_tracking()
