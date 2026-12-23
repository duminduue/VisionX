"""Capture a desktop screenshot to a chosen folder with safe file naming."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Callable


@dataclass(frozen=True)
class ScreenshotResult:
    success: bool
    path: str | None = None
    message: str = ""


class ScreenshotCapture:
    """Save screenshots using an injectable capture backend for easy testing."""

    def __init__(
        self,
        output_dir: str | Path = "screenshots",
        capture: Callable[[], object] | None = None,
        clock: Callable[[], datetime] | None = None,
    ) -> None:
        self.output_dir = Path(output_dir)
        self._capture = capture or self._default_capture
        self._clock = clock or datetime.now

    @staticmethod
    def _default_capture() -> object:
        try:
            import pyautogui
        except ImportError as exc:
            raise RuntimeError(
                "Screenshot capture requires pyautogui. Install it with: pip install pyautogui"
            ) from exc
        return pyautogui.screenshot()

    def capture_screenshot(self) -> ScreenshotResult:
        timestamp = self._clock().strftime("%Y%m%d_%H%M%S_%f")
        destination = self.output_dir / f"visionx_screenshot_{timestamp}.png"

        try:
            self.output_dir.mkdir(parents=True, exist_ok=True)
            image = self._capture()
            save = getattr(image, "save", None)
            if not callable(save):
                return ScreenshotResult(False, message="Screenshot backend returned an invalid image.")
            save(destination)
        except (OSError, RuntimeError) as exc:
            return ScreenshotResult(False, message=f"Screenshot failed: {exc}")

        return ScreenshotResult(
            True, path=str(destination), message=f"Screenshot saved to {destination}."
        )
