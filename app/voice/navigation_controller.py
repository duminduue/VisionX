"""Execute simple voice navigation commands using safe keyboard shortcuts."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable


@dataclass(frozen=True)
class NavigationResult:
    success: bool
    action: str | None = None
    message: str = ""


class NavigationController:
    """Send browser-style back/forward shortcuts through an injectable key backend."""

    _KEYS = {
        "back": ("alt", "left"),
        "forward": ("alt", "right"),
    }

    def __init__(self, hotkey: Callable[..., object] | None = None) -> None:
        self._hotkey = hotkey or self._default_hotkey

    @staticmethod
    def _default_hotkey(*keys: str) -> object:
        try:
            import pyautogui
        except ImportError as exc:
            raise RuntimeError(
                "Navigation commands require pyautogui. Install it with: pip install pyautogui"
            ) from exc
        return pyautogui.hotkey(*keys)

    def navigate(self, action: str) -> NavigationResult:
        normalized = action.strip().lower() if action else ""
        keys = self._KEYS.get(normalized)
        if keys is None:
            return NavigationResult(False, message="Action must be 'back' or 'forward'.")

        try:
            self._hotkey(*keys)
        except (RuntimeError, OSError) as exc:
            return NavigationResult(False, action=normalized, message=f"Navigation failed: {exc}")

        return NavigationResult(True, action=normalized, message=f"Navigated {normalized}.")

    def back(self) -> NavigationResult:
        return self.navigate("back")

    def forward(self) -> NavigationResult:
        return self.navigate("forward")
