"""Switch between open Windows desktop windows using a safe title match."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable


@dataclass(frozen=True)
class WindowSwitchResult:
    success: bool
    target: str | None = None
    window_title: str | None = None
    message: str = ""


class WindowSwitcher:
    """Find visible windows by title and bring a matching window to the foreground."""

    def __init__(
        self,
        title_provider: Callable[[], list[str]] | None = None,
        activator: Callable[[str], bool] | None = None,
    ) -> None:
        self._title_provider = title_provider or self._get_windows_titles
        self._activator = activator or self._activate_window

    @staticmethod
    def _get_windows_titles() -> list[str]:
        try:
            import pygetwindow

            return [title for title in pygetwindow.getAllTitles() if title.strip()]
        except ImportError as exc:
            raise RuntimeError(
                "Window switching requires pygetwindow. Install it with: pip install pygetwindow"
            ) from exc

    @staticmethod
    def _activate_window(title: str) -> bool:
        try:
            import pygetwindow

            matches = pygetwindow.getWindowsWithTitle(title)
            if not matches:
                return False
            matches[0].activate()
            return True
        except (ImportError, OSError):
            return False

    def switch(self, target: str | None) -> WindowSwitchResult:
        if not target or not target.strip():
            return WindowSwitchResult(False, message="Please specify a window to switch to.")

        normalized = " ".join(target.strip().lower().split())
        try:
            titles = self._title_provider()
        except RuntimeError as exc:
            return WindowSwitchResult(False, target=target, message=str(exc))

        matching = [
            title for title in titles
            if normalized in " ".join(title.lower().split())
        ]
        if not matching:
            return WindowSwitchResult(
                False, target=target, message=f"No open window matches '{target.strip()}'."
            )

        title = matching[0]
        if not self._activator(title):
            return WindowSwitchResult(
                False, target=target, window_title=title,
                message=f"Found '{title}', but could not activate it.",
            )

        return WindowSwitchResult(
            True, target=target, window_title=title, message=f"Switched to '{title}'."
        )
