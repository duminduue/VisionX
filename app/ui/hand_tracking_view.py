"""Hand landmark overlay visualization panel for VisionX."""

from __future__ import annotations


def create_hand_tracking_view(parent=None):
    """Create a panel that displays hand tracking status and landmark counts."""
    try:
        from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QProgressBar
        from PySide6.QtCore import Qt
    except ImportError as exc:
        raise RuntimeError("PySide6 is required for hand tracking visualization.") from exc

    class HandTrackingView(QWidget):
        def __init__(self, parent=None):
            super().__init__(parent)
            self.setObjectName("handTrackingView")
            layout = QVBoxLayout(self)
            self.status_label = QLabel("Hand tracking: inactive")
            self.status_label.setObjectName("handTrackingStatus")
            self.landmark_label = QLabel("Detected landmarks: 0")
            self.landmark_label.setObjectName("handLandmarkCount")
            self.confidence_bar = QProgressBar()
            self.confidence_bar.setObjectName("handTrackingConfidence")
            self.confidence_bar.setRange(0, 100)
            self.confidence_bar.setValue(0)
            self.confidence_bar.setFormat("Confidence %p%")
            layout.addWidget(self.status_label)
            layout.addWidget(self.landmark_label)
            layout.addWidget(self.confidence_bar)

        def update_tracking(self, active: bool, landmark_count: int = 0, confidence: float = 0.0):
            if landmark_count < 0:
                raise ValueError("landmark_count cannot be negative")
            if not 0.0 <= confidence <= 1.0:
                raise ValueError("confidence must be between 0 and 1")
            self.status_label.setText("Hand tracking: active" if active else "Hand tracking: inactive")
            self.landmark_label.setText(f"Detected landmarks: {landmark_count}")
            self.confidence_bar.setValue(round(confidence * 100))

    return HandTrackingView(parent)
