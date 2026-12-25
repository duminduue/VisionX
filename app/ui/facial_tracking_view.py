"""Facial and head-pose tracking visualization panel for VisionX."""

from __future__ import annotations


def create_facial_tracking_view(parent=None):
    """Create a widget showing face tracking state, head pose, and confidence."""
    try:
        from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QProgressBar
    except ImportError as exc:
        raise RuntimeError("PySide6 is required for facial tracking visualization.") from exc

    class FacialTrackingView(QWidget):
        def __init__(self, parent=None):
            super().__init__(parent)
            self.setObjectName("facialTrackingView")
            layout = QVBoxLayout(self)
            self.status_label = QLabel("Facial tracking: inactive")
            self.status_label.setObjectName("facialTrackingStatus")
            self.pose_label = QLabel("Head pose: —")
            self.pose_label.setObjectName("headPose")
            self.confidence_bar = QProgressBar()
            self.confidence_bar.setObjectName("facialTrackingConfidence")
            self.confidence_bar.setRange(0, 100)
            self.confidence_bar.setValue(0)
            self.confidence_bar.setFormat("Face confidence %p%")
            layout.addWidget(self.status_label)
            layout.addWidget(self.pose_label)
            layout.addWidget(self.confidence_bar)

        def update_tracking(self, active: bool, yaw: float | None = None,
                            pitch: float | None = None, roll: float | None = None,
                            confidence: float = 0.0):
            pose_values = (yaw, pitch, roll)
            if any(value is None for value in pose_values) and not all(
                value is None for value in pose_values
            ):
                raise ValueError("yaw, pitch, and roll must all be provided or all be None")
            if not 0.0 <= confidence <= 1.0:
                raise ValueError("confidence must be between 0 and 1")
            self.status_label.setText(
                "Facial tracking: active" if active else "Facial tracking: inactive"
            )
            if yaw is None:
                self.pose_label.setText("Head pose: —")
            else:
                self.pose_label.setText(
                    f"Head pose: yaw {yaw:.1f}°, pitch {pitch:.1f}°, roll {roll:.1f}°"
                )
            self.confidence_bar.setValue(round(confidence * 100))

    return FacialTrackingView(parent)
