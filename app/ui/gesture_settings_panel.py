"""Gesture recognition settings panel for VisionX."""

from __future__ import annotations


def create_gesture_settings_panel(parent=None):
    """Create UI controls for gesture sensitivity, smoothing, and click debounce."""
    try:
        from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QSlider, QCheckBox
        from PySide6.QtCore import Qt
    except ImportError as exc:
        raise RuntimeError("PySide6 is required for gesture settings.") from exc

    class GestureSettingsPanel(QWidget):
        def __init__(self, parent=None):
            super().__init__(parent)
            self.setObjectName("gestureSettingsPanel")
            layout = QVBoxLayout(self)

            self.sensitivity_label = QLabel("Cursor sensitivity: 50")
            self.sensitivity_label.setObjectName("gestureSensitivityLabel")
            self.sensitivity_slider = QSlider(Qt.Orientation.Horizontal)
            self.sensitivity_slider.setObjectName("gestureSensitivitySlider")
            self.sensitivity_slider.setRange(1, 100)
            self.sensitivity_slider.setValue(50)
            self.sensitivity_slider.valueChanged.connect(
                lambda value: self.sensitivity_label.setText(f"Cursor sensitivity: {value}")
            )

            self.smoothing_label = QLabel("Cursor smoothing: 5")
            self.smoothing_label.setObjectName("gestureSmoothingLabel")
            self.smoothing_slider = QSlider(Qt.Orientation.Horizontal)
            self.smoothing_slider.setObjectName("gestureSmoothingSlider")
            self.smoothing_slider.setRange(0, 20)
            self.smoothing_slider.setValue(5)
            self.smoothing_slider.valueChanged.connect(
                lambda value: self.smoothing_label.setText(f"Cursor smoothing: {value}")
            )

            self.click_debounce = QCheckBox("Enable click debounce")
            self.click_debounce.setObjectName("gestureClickDebounce")
            self.click_debounce.setChecked(True)

            layout.addWidget(self.sensitivity_label)
            layout.addWidget(self.sensitivity_slider)
            layout.addWidget(self.smoothing_label)
            layout.addWidget(self.smoothing_slider)
            layout.addWidget(self.click_debounce)

        def get_settings(self) -> dict:
            return {
                "sensitivity": self.sensitivity_slider.value(),
                "smoothing": self.smoothing_slider.value(),
                "click_debounce": self.click_debounce.isChecked(),
            }

        def set_settings(self, settings: dict):
            sensitivity = int(settings.get("sensitivity", 50))
            smoothing = int(settings.get("smoothing", 5))
            if not 1 <= sensitivity <= 100:
                raise ValueError("sensitivity must be between 1 and 100")
            if not 0 <= smoothing <= 20:
                raise ValueError("smoothing must be between 0 and 20")
            self.sensitivity_slider.setValue(sensitivity)
            self.smoothing_slider.setValue(smoothing)
            self.click_debounce.setChecked(bool(settings.get("click_debounce", True)))

    return GestureSettingsPanel(parent)
