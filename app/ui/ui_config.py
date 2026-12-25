"""Configuration and lazy Qt application bootstrap for VisionX UI."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class UIConfig:
    app_name: str = "VisionX"
    organization_name: str = "VisionX"
    default_width: int = 1280
    default_height: int = 800
    minimum_width: int = 960
    minimum_height: int = 640
    theme: str = "dark"

    def __post_init__(self) -> None:
        if not self.app_name.strip():
            raise ValueError("app_name cannot be empty")
        if self.default_width < self.minimum_width or self.default_height < self.minimum_height:
            raise ValueError("default window size must be at least the minimum size")
        if self.minimum_width <= 0 or self.minimum_height <= 0:
            raise ValueError("minimum window dimensions must be positive")
        if self.theme not in {"dark", "light", "system"}:
            raise ValueError("theme must be dark, light, or system")


def create_application(config: UIConfig | None = None, argv: list[str] | None = None):
    """Create QApplication only when called, keeping module import Qt-optional."""
    try:
        from PySide6.QtWidgets import QApplication
    except ImportError as exc:
        raise RuntimeError(
            "PySide6 is required for the VisionX desktop UI. "
            "Install dependencies with: python -m pip install -r requirements.txt"
        ) from exc

    settings = config or UIConfig()
    app = QApplication(argv or [])
    app.setApplicationName(settings.app_name)
    app.setOrganizationName(settings.organization_name)
    return app
