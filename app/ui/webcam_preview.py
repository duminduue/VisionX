"""Live webcam preview widget with safe frame updates for VisionX."""

from __future__ import annotations


def create_webcam_preview(parent=None):
    """Create a QLabel preview and helper methods for displaying OpenCV frames."""
    try:
        from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout
        from PySide6.QtCore import Qt
        from PySide6.QtGui import QPixmap
    except ImportError as exc:
        raise RuntimeError("PySide6 is required for webcam preview.") from exc

    class WebcamPreview(QWidget):
        def __init__(self, parent=None):
            super().__init__(parent)
            self.setObjectName("webcamPreview")
            layout = QVBoxLayout(self)
            self.image_label = QLabel("Camera preview — stopped")
            self.image_label.setObjectName("webcamImage")
            self.image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            self.image_label.setMinimumSize(320, 240)
            self.image_label.setStyleSheet(
                "QLabel { background: #030712; color: #9ca3af; "
                "border: 1px solid #374151; border-radius: 8px; }"
            )
            layout.addWidget(self.image_label)

        def show_frame(self, frame) -> bool:
            """Display a BGR numpy frame; return False for invalid input."""
            if frame is None or getattr(frame, "size", 0) == 0:
                self.show_message("No camera frame")
                return False
            try:
                import cv2
                from PySide6.QtGui import QImage
                import numpy as np

                if not isinstance(frame, np.ndarray) or frame.ndim != 3:
                    self.show_message("Unable to display frame")
                    return False
                if frame.shape[2] != 3 or frame.dtype != np.uint8:
                    self.show_message("Unsupported frame format")
                    return False
                rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                height, width, channels = rgb.shape
                image = QImage(
                    rgb.data, width, height, channels * width,
                    QImage.Format.Format_RGB888,
                ).copy()
                pixmap = QPixmap.fromImage(image)
                self.image_label.setPixmap(
                    pixmap.scaled(
                        self.image_label.size(),
                        Qt.AspectRatioMode.KeepAspectRatio,
                        Qt.TransformationMode.SmoothTransformation,
                    )
                )
                self.image_label.setText("")
                return True
            except (ImportError, ValueError, TypeError, AttributeError, cv2.error):
                self.show_message("Unable to display frame")
                return False

        def show_message(self, message: str) -> None:
            self.image_label.setPixmap(QPixmap())
            self.image_label.setText(str(message))

    return WebcamPreview(parent)
