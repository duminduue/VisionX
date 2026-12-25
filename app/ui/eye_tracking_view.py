"""Eye tracking and gaze visualization panel for VisionX."""

from __future__ import annotations


def create_eye_tracking_view(parent=None):
    """Create a widget showing eye-tracking status, gaze point, and confidence."""
    try:
        from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QProgressBar
    except ImportError as exc:
        raise RuntimeError("PySide6 is required for eye tracking visualization.") from exc

    class EyeTrackingView(QWidget):
        def __init__(self, parent=None):
            super().__init__(parent)
            self.setObjectName("eyeTrackingView")
            layout = QVBoxLayout(self)
            self.status_label = QLabel("Eye tracking: inactive")
            self.status_label.setObjectName("eyeTrackingStatus")
            self.gaze_label = QLabel("Gaze position: —")
            self.gaze_label.setObjectName("gazePosition")
            self.confidence_bar = QProgressBar()
            self.confidence_bar.setObjectName("eyeTrackingConfidence")
            self.confidence_bar.setRange(0, 100)
            self.confidence_bar.setValue(0)
            self.confidence_bar.setFormat("Gaze confidence %p%")
            layout.addWidget(self.status_label)
            layout.addWidget(self.gaze_label)
            layout.addWidget(self.confidence_bar)

        def update_tracking(self, active: bool, gaze_x: int | None = None,
                            gaze_y: int | None = None, confidence: float = 0.0):
            if (gaze_x is None) != (gaze_y is None):
                raise ValueError("gaze_x and gaze_y must both be provided or both be None")
            if not 0.0 <= confidence <= 1.0:
                raise ValueError("confidence must be between 0 and 1")
            self.status_label.setText("Eye tracking: active" if active else "Eye tracking: inactive")
            if gaze_x is None:
                self.gaze_label.setText("Gaze position: —")
            else:
                self.gaze_label.setText(f"Gaze position: ({gaze_x}, {gaze_y})")
            self.confidence_bar.setValue(round(confidence * 100))

    return EyeTrackingView(parent)
