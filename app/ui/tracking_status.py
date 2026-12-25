"""Reusable tracking status indicators for VisionX UI."""

from __future__ import annotations


def create_tracking_status_panel(parent=None):
    """Create a panel with camera, hand, eye, face, and voice status indicators."""
    try:
        from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel
    except ImportError as exc:
        raise RuntimeError("PySide6 is required for tracking status indicators.") from exc

    class TrackingStatusPanel(QWidget):
        TRACKS = ("camera", "hand", "eye", "face", "voice")

        def __init__(self, parent=None):
            super().__init__(parent)
            self.setObjectName("trackingStatusPanel")
            layout = QVBoxLayout(self)
            self.indicators = {}
            for track in self.TRACKS:
                label = QLabel(f"{track.title()} tracking: inactive")
                label.setObjectName(f"{track}TrackingIndicator")
                label.setProperty("active", False)
                self.indicators[track] = label
                layout.addWidget(label)

        def set_status(self, track: str, active: bool, detail: str | None = None):
            if track not in self.indicators:
                raise ValueError(f"Unknown tracking type: {track}")
            label = self.indicators[track]
            state = "active" if active else "inactive"
            suffix = f" — {detail}" if detail else ""
            label.setText(f"{track.title()} tracking: {state}{suffix}")
            label.setProperty("active", bool(active))
            label.setStyleSheet(
                "QLabel { color: #34d399; }" if active
                else "QLabel { color: #9ca3af; }"
            )

        def get_status(self, track: str) -> bool:
            if track not in self.indicators:
                raise ValueError(f"Unknown tracking type: {track}")
            return bool(self.indicators[track].property("active"))

    return TrackingStatusPanel(parent)
