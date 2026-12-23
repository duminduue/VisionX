"""Close a matching desktop window by title, without force-killing processes."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable


@dataclass(frozen=True)
class WindowCloseResult:
    success: bool
    target: str | None = None
    window_title: str | None = None
    message: str = ""


class WindowCloser:
    """Find a window by title and request a normal close through the OS window API."""

    def __init__(
        self,
        title_provider: Callable[[], list[str]] | None = None,
        closer: Callable[[str], bool] | None = None,
    ) -> None:
        self._title_provider = title_provider or self._get_windows_titles
        self._closer = closer or self._close_window

    @staticmethod
    def _get_windows_titles() -> list[str]:
        try:
            import pygetwindow

            return [title for title in pygetwindow.getAllTitles() if title.strip()]
        except ImportError as exc:
            raise RuntimeError(
                "Window closing requires pygetwindow. Install it with: pip install pygetwindow"
            ) from exc

    @staticmethod
    def _close_window(title: str) -> bool:
        try:
            import pygetwindow

            matches = pygetwindow.getWindowsWithTitle(title)
            if not matches:
                return False
            matches[0].close()
            return True
        except (ImportError, OSError):
            return False

    def close(self, target: str | None) -> WindowCloseResult:
        if not target or not target.strip():
            return WindowCloseResult(False, message="Please specify a window to close.")

        normalized = " ".join(target.strip().lower().split())
        try:
            titles = self._title_provider()
        except RuntimeError as exc:
            return WindowCloseResult(False, target=target, message=str(exc))

        matching = [
            title for title in titles
            if normalized in " ".join(title.lower().split())
        ]
        if not matching:
            return WindowCloseResult(
                False, target=target, message=f"No open window matches '{target.strip()}'."
            )

        title = matching[0]
        if not self._closer(title):
            return WindowCloseResult(
                False, target=target, window_title=title,
                message=f"Found '{title}', but could not close it.",
            )

        return WindowCloseResult(
            True, target=target, window_title=title,
            message=f"Close request sent to '{title}'.",
        )
