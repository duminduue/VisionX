"""Control mode selector widget for VisionX desktop UI."""

from __future__ import annotations


def create_control_mode_selector(parent=None, initial_mode: str = "Gesture"):
    """Create a mode selector for Gesture, Eye, Voice, Facial, and Multimodal."""
    try:
        from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QComboBox
    except ImportError as exc:
        raise RuntimeError("PySide6 is required for control mode selection.") from exc

    class ControlModeSelector(QWidget):
        MODES = ("Gesture", "Eye Tracking", "Voice", "Facial Tracking", "Multimodal")

        def __init__(self, parent=None, mode="Gesture"):
            super().__init__(parent)
            if mode not in self.MODES:
                raise ValueError(f"Unsupported control mode: {mode}")
            self.setObjectName("controlModeSelector")
            layout = QVBoxLayout(self)
            self.label = QLabel("Control Mode")
            self.label.setObjectName("controlModeLabel")
            self.combo = QComboBox()
            self.combo.setObjectName("controlModeCombo")
            self.combo.addItems(self.MODES)
            self.combo.setCurrentText(mode)
            layout.addWidget(self.label)
            layout.addWidget(self.combo)

        @property
        def selected_mode(self) -> str:
            return self.combo.currentText()

        def set_mode(self, mode: str):
            if mode not in self.MODES:
                raise ValueError(f"Unsupported control mode: {mode}")
            self.combo.setCurrentText(mode)

    return ControlModeSelector(parent, initial_mode)
