"""Eye tracking calibration interface for VisionX."""

from __future__ import annotations


def create_eye_calibration_panel(parent=None):
    """Create a simple nine-point calibration UI with progress and status."""
    try:
        from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QProgressBar, QGridLayout
    except ImportError as exc:
        raise RuntimeError("PySide6 is required for eye calibration UI.") from exc

    class EyeCalibrationPanel(QWidget):
        def __init__(self, parent=None):
            super().__init__(parent)
            self.setObjectName("eyeCalibrationPanel")
            self.current_point = 0
            self.total_points = 9
            layout = QVBoxLayout(self)
            self.status_label = QLabel("Calibration ready")
            self.status_label.setObjectName("calibrationStatus")
            self.progress = QProgressBar()
            self.progress.setObjectName("calibrationProgress")
            self.progress.setRange(0, self.total_points)
            self.progress.setValue(0)
            self.point_grid = QGridLayout()
            self.points = []
            for index in range(self.total_points):
                button = QPushButton(f"Point {index + 1}")
                button.setObjectName(f"calibrationPoint{index + 1}")
                button.setEnabled(False)
                self.points.append(button)
                self.point_grid.addWidget(button, index // 3, index % 3)
            self.start_button = QPushButton("Start Calibration")
            self.start_button.setObjectName("calibrationStartButton")
            self.start_button.clicked.connect(self.start_calibration)
            self.next_button = QPushButton("Capture Point")
            self.next_button.setObjectName("calibrationCaptureButton")
            self.next_button.setEnabled(False)
            self.next_button.clicked.connect(self.capture_point)
            self.reset_button = QPushButton("Reset")
            self.reset_button.setObjectName("calibrationResetButton")
            self.reset_button.clicked.connect(self.reset_calibration)
            layout.addWidget(self.status_label)
            layout.addWidget(self.progress)
            layout.addLayout(self.point_grid)
            layout.addWidget(self.start_button)
            layout.addWidget(self.next_button)
            layout.addWidget(self.reset_button)

        def start_calibration(self):
            self.current_point = 0
            self.progress.setValue(0)
            for button in self.points:
                button.setEnabled(True)
            self.start_button.setEnabled(False)
            self.next_button.setEnabled(True)
            self.status_label.setText("Calibration started — point 1 of 9")

        def capture_point(self):
            if self.current_point >= self.total_points:
                return False
            self.points[self.current_point].setEnabled(False)
            self.current_point += 1
            self.progress.setValue(self.current_point)
            if self.current_point == self.total_points:
                self.next_button.setEnabled(False)
                self.start_button.setEnabled(True)
                self.status_label.setText("Calibration complete")
            else:
                self.status_label.setText(
                    f"Calibration progress — point {self.current_point + 1} of 9"
                )
            return True

        def reset_calibration(self):
            self.current_point = 0
            self.progress.setValue(0)
            for button in self.points:
                button.setEnabled(False)
            self.start_button.setEnabled(True)
            self.next_button.setEnabled(False)
            self.status_label.setText("Calibration ready")

    return EyeCalibrationPanel(parent)
