"""Error display panel for VisionX desktop UI."""

from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QTextEdit, QPushButton


class ErrorDisplay(QWidget):
    """Present the latest error and a clearable error history."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("errorDisplay")
        self.latest_error = QLabel("No errors")
        self.latest_error.setWordWrap(True)
        self.history = QTextEdit()
        self.history.setReadOnly(True)
        self.clear_button = QPushButton("Clear errors")
        self.clear_button.clicked.connect(self.clear_errors)
        layout = QVBoxLayout(self)
        layout.addWidget(self.latest_error)
        layout.addWidget(self.history)
        layout.addWidget(self.clear_button)

    def show_error(self, message, details=None):
        message = str(message).strip()
        if not message:
            raise ValueError("error message cannot be empty")
        self.latest_error.setText(f"ERROR: {message}")
        entry = message if details is None else f"{message}\nDetails: {details}"
        if self.history.toPlainText():
            self.history.append(entry)
        else:
            self.history.setPlainText(entry)

    def clear_errors(self):
        self.latest_error.setText("No errors")
        self.history.clear()


def create_error_display(parent=None):
    return ErrorDisplay(parent)
