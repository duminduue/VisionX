"""Lightweight in-app notification widget for VisionX."""

from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton
from PySide6.QtCore import Signal


class NotificationSystem(QWidget):
    """Display status notifications and allow users to clear them."""

    notification_sent = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("notificationSystem")
        self.message_label = QLabel("No notifications")
        self.message_label.setWordWrap(True)
        self.clear_button = QPushButton("Clear notification")
        self.clear_button.clicked.connect(self.clear_notification)
        layout = QVBoxLayout(self)
        layout.addWidget(self.message_label)
        layout.addWidget(self.clear_button)
        self.clear_button.setEnabled(False)

    def show_notification(self, message, level="info"):
        message = str(message).strip()
        if not message:
            raise ValueError("notification message cannot be empty")
        if level not in ("info", "success", "warning", "error"):
            raise ValueError("level must be info, success, warning, or error")
        self.message_label.setText(f"{level.upper()}: {message}")
        self.clear_button.setEnabled(True)
        self.notification_sent.emit(message)

    def clear_notification(self):
        self.message_label.setText("No notifications")
        self.clear_button.setEnabled(False)


def create_notification_system(parent=None):
    return NotificationSystem(parent)
