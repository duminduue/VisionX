"""Professional responsive dashboard layout for VisionX main window."""

from __future__ import annotations


def build_dashboard(parent=None):
    """Return a dashboard QWidget with overview cards and a content grid."""
    try:
        from PySide6.QtWidgets import (
            QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame, QGridLayout,
        )
    except ImportError as exc:
        raise RuntimeError("PySide6 is required to build the VisionX dashboard.") from exc

    dashboard = QWidget(parent)
    dashboard.setObjectName("visionxDashboard")
    root = QVBoxLayout(dashboard)
    root.setContentsMargins(24, 20, 24, 20)
    root.setSpacing(18)

    title = QLabel("Dashboard")
    title.setObjectName("dashboardTitle")
    subtitle = QLabel("Overview of your multimodal computer interaction")
    subtitle.setObjectName("dashboardSubtitle")
    root.addWidget(title)
    root.addWidget(subtitle)

    summary = QHBoxLayout()
    for label, value, object_name in (
        ("SYSTEM STATUS", "Standby", "systemStatusCard"),
        ("ACTIVE MODE", "Gesture", "activeModeCard"),
        ("CAMERA", "Not started", "cameraStatusCard"),
        ("AI ASSISTANT", "Ready", "assistantStatusCard"),
    ):
        card = QFrame()
        card.setObjectName(object_name)
        card_layout = QVBoxLayout(card)
        caption = QLabel(label)
        caption.setObjectName("cardCaption")
        status = QLabel(value)
        status.setObjectName("cardValue")
        card_layout.addWidget(caption)
        card_layout.addWidget(status)
        summary.addWidget(card)
    root.addLayout(summary)

    panels = QGridLayout()
    panels.setSpacing(16)
    for row, col, title_text, description in (
        (0, 0, "Live Vision", "Webcam preview and tracking overlays"),
        (0, 1, "Interaction Controls", "Select a mode and manage tracking"),
        (1, 0, "Performance", "Frame rate and processing status"),
        (1, 1, "Voice Assistant", "Voice command and assistant status"),
    ):
        panel = QFrame()
        panel.setObjectName("dashboardPanel")
        panel_layout = QVBoxLayout(panel)
        heading = QLabel(title_text)
        heading.setObjectName("panelHeading")
        detail = QLabel(description)
        detail.setObjectName("panelDescription")
        detail.setWordWrap(True)
        panel_layout.addWidget(heading)
        panel_layout.addWidget(detail)
        panel_layout.addStretch(1)
        panels.addWidget(panel, row, col)
    root.addLayout(panels, 1)

    dashboard.setStyleSheet("""
        QWidget#visionxDashboard { background: #111827; }
        QLabel#dashboardTitle { font-size: 26px; font-weight: 700; color: #f9fafb; }
        QLabel#dashboardSubtitle { font-size: 13px; color: #9ca3af; }
        QFrame#systemStatusCard, QFrame#activeModeCard, QFrame#cameraStatusCard,
        QFrame#assistantStatusCard { background: #1f2937; border: 1px solid #374151;
            border-radius: 10px; padding: 8px; }
        QLabel#cardCaption { color: #9ca3af; font-size: 10px; font-weight: 600; }
        QLabel#cardValue { color: #60a5fa; font-size: 18px; font-weight: 700; }
        QFrame#dashboardPanel { background: #1f2937; border: 1px solid #374151;
            border-radius: 12px; padding: 10px; }
        QLabel#panelHeading { font-size: 17px; font-weight: 600; color: #f3f4f6; }
        QLabel#panelDescription { font-size: 12px; color: #9ca3af; }
    """)
    return dashboard
