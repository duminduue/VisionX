"""Initial professional VisionX desktop main window using PySide6."""

from __future__ import annotations

from app.ui.ui_config import UIConfig


def create_main_window(config: UIConfig | None = None):
    """Build and return the main QMainWindow; QApplication must exist first."""
    try:
        from PySide6.QtWidgets import QMainWindow, QLabel, QWidget, QVBoxLayout
        from PySide6.QtCore import Qt
    except ImportError as exc:
        raise RuntimeError("PySide6 is required. Install it with pip install PySide6.") from exc

    settings = config or UIConfig()
    window = QMainWindow()
    window.setWindowTitle(f"{settings.app_name} — AI-Controlled Computer")
    window.resize(settings.default_width, settings.default_height)
    window.setMinimumSize(settings.minimum_width, settings.minimum_height)

    central = QWidget(window)
    layout = QVBoxLayout(central)
    heading = QLabel("VisionX")
    heading.setObjectName("visionxHeading")
    heading.setAlignment(Qt.AlignmentFlag.AlignCenter)
    subtitle = QLabel("AI-Controlled Computer • Multimodal Interaction")
    subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
    layout.addWidget(heading)
    layout.addWidget(subtitle)
    layout.addStretch(1)
    window.setCentralWidget(central)

    window.setStyleSheet("""
        QMainWindow { background: #111827; color: #f3f4f6; }
        QWidget { color: #f3f4f6; }
        QLabel#visionxHeading { font-size: 32px; font-weight: 700; color: #60a5fa; }
        QLabel { font-size: 14px; }
    """)
    return window
