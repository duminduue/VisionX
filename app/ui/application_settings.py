"""Application settings panel for VisionX."""

from PySide6.QtWidgets import QWidget, QVBoxLayout, QFormLayout, QComboBox, QCheckBox, QSpinBox, QPushButton


class ApplicationSettingsPanel(QWidget):
    """Basic UI preferences with validated getters and setters."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("applicationSettingsPanel")

        self.theme_combo = QComboBox()
        self.theme_combo.addItems(["Dark", "Light"])
        self.start_with_windows = QCheckBox()
        self.show_notifications = QCheckBox()
        self.camera_index = QSpinBox()
        self.camera_index.setRange(0, 10)
        self.camera_index.setValue(0)

        form = QFormLayout()
        form.addRow("Theme", self.theme_combo)
        form.addRow("Start with Windows", self.start_with_windows)
        form.addRow("Show notifications", self.show_notifications)
        form.addRow("Camera index", self.camera_index)

        self.reset_button = QPushButton("Reset to defaults")
        self.reset_button.clicked.connect(self.reset_settings)
        layout = QVBoxLayout(self)
        layout.addLayout(form)
        layout.addWidget(self.reset_button)
        self.reset_settings()

    def get_settings(self):
        return {
            "theme": self.theme_combo.currentText(),
            "start_with_windows": self.start_with_windows.isChecked(),
            "show_notifications": self.show_notifications.isChecked(),
            "camera_index": self.camera_index.value(),
        }

    def set_settings(self, settings):
        if "theme" in settings and settings["theme"] not in ("Dark", "Light"):
            raise ValueError("theme must be Dark or Light")
        if "camera_index" in settings and not 0 <= int(settings["camera_index"]) <= 10:
            raise ValueError("camera_index must be between 0 and 10")
        if "theme" in settings:
            self.theme_combo.setCurrentText(settings["theme"])
        if "start_with_windows" in settings:
            self.start_with_windows.setChecked(bool(settings["start_with_windows"]))
        if "show_notifications" in settings:
            self.show_notifications.setChecked(bool(settings["show_notifications"]))
        if "camera_index" in settings:
            self.camera_index.setValue(int(settings["camera_index"]))

    def reset_settings(self):
        self.set_settings({
            "theme": "Dark",
            "start_with_windows": False,
            "show_notifications": True,
            "camera_index": 0,
        })


def create_application_settings_panel(parent=None):
    return ApplicationSettingsPanel(parent)
