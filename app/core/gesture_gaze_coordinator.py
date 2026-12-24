"""Coordinate simultaneous gesture and gaze cursor inputs."""

from __future__ import annotations

from app.core.unified_input import InputAction, InputSource, UnifiedInput


class GestureGazeCoordinator:
    """Resolve gesture/gaze cursor ownership and optionally blend coordinates."""

    def __init__(self, gaze_weight: float = 0.5) -> None:
        if not 0.0 <= gaze_weight <= 1.0:
            raise ValueError("gaze_weight must be between 0 and 1")
        self.gaze_weight = gaze_weight

    @staticmethod
    def _is_cursor_move(event: UnifiedInput) -> bool:
        return event.action is InputAction.MOVE_CURSOR and event.source in {
            InputSource.GESTURE,
            InputSource.EYE_TRACKING,
        }

    def coordinate(
        self,
        gesture_event: UnifiedInput | None,
        gaze_event: UnifiedInput | None,
    ) -> UnifiedInput | None:
        gesture_valid = gesture_event is not None and self._is_cursor_move(gesture_event)
        gaze_valid = gaze_event is not None and self._is_cursor_move(gaze_event)

        if gesture_valid and gaze_valid:
            gx, gy = gesture_event.payload.get("x"), gesture_event.payload.get("y")
            ex, ey = gaze_event.payload.get("x"), gaze_event.payload.get("y")
            if all(isinstance(v, (int, float)) for v in (gx, gy, ex, ey)):
                weight = self.gaze_weight
                payload = {
                    "x": (1 - weight) * gx + weight * ex,
                    "y": (1 - weight) * gy + weight * ey,
                    "gesture_confidence": gesture_event.confidence,
                    "gaze_confidence": gaze_event.confidence,
                }
                return UnifiedInput(
                    source=InputSource.GESTURE,
                    action=InputAction.MOVE_CURSOR,
                    confidence=min(gesture_event.confidence, gaze_event.confidence),
                    payload=payload,
                )
            # When coordinates are unavailable, gaze is the preferred fine control.
            return gaze_event

        if gaze_valid:
            return gaze_event
        if gesture_valid:
            return gesture_event
        return None
