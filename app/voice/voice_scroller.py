"""Execute voice-controlled scrolling with bounded, injectable mouse actions."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable


@dataclass(frozen=True)
class ScrollResult:
    success: bool
    direction: str | None = None
    amount: int = 0
    message: str = ""


class VoiceScroller:
    """Scroll up or down using a small bounded number of mouse wheel units."""

    MIN_AMOUNT = 1
    MAX_AMOUNT = 10

    def __init__(self, scroll: Callable[[int], object] | None = None) -> None:
        self._scroll = scroll or self._default_scroll

    @staticmethod
    def _default_scroll(amount: int) -> object:
        try:
            import pyautogui
        except ImportError as exc:
            raise RuntimeError(
                "Voice scrolling requires pyautogui. Install it with: pip install pyautogui"
            ) from exc
        return pyautogui.scroll(amount)

    def scroll(self, direction: str, amount: int = 3) -> ScrollResult:
        normalized = direction.strip().lower() if direction else ""
        if normalized not in {"up", "down"}:
            return ScrollResult(False, message="Direction must be 'up' or 'down'.")

        try:
            steps = int(amount)
        except (TypeError, ValueError):
            return ScrollResult(False, direction=normalized, message="Scroll amount must be an integer.")

        if not self.MIN_AMOUNT <= steps <= self.MAX_AMOUNT:
            return ScrollResult(
                False, direction=normalized,
                message=f"Scroll amount must be between {self.MIN_AMOUNT} and {self.MAX_AMOUNT}.",
            )

        signed_amount = steps if normalized == "up" else -steps
        try:
            self._scroll(signed_amount)
        except (RuntimeError, OSError) as exc:
            return ScrollResult(False, direction=normalized, amount=steps, message=f"Scroll failed: {exc}")

        return ScrollResult(
            True, direction=normalized, amount=steps,
            message=f"Scrolled {normalized} by {steps} steps.",
        )

    def scroll_up(self, amount: int = 3) -> ScrollResult:
        return self.scroll("up", amount)

    def scroll_down(self, amount: int = 3) -> ScrollResult:
        return self.scroll("down", amount)
