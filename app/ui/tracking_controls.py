"""Start, stop, pause, and resume controls for VisionX tracking."""

from PySide6.QtWidgets import QWidget, QHBoxLayout, QPushButton, QLabel


class TrackingControls(QWidget):
    """Emit control signals and maintain a simple tracking state."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("trackingControls")
        self.state_label = QLabel("Stopped")
        self.start_button = QPushButton("Start")
        self.stop_button = QPushButton("Stop")
        self.pause_button = QPushButton("Pause")
        self.resume_button = QPushButton("Resume")

        self.start_button.clicked.connect(self.start_tracking)
        self.stop_button.clicked.connect(self.stop_tracking)
        self.pause_button.clicked.connect(self.pause_tracking)
        self.resume_button.clicked.connect(self.resume_tracking)

        layout = QHBoxLayout(self)
        for widget in (self.start_button, self.stop_button, self.pause_button, self.resume_button, self.state_label):
            layout.addWidget(widget)
        self._state = "stopped"
        self._refresh()

    @property
    def state(self):
        return self._state

    def start_tracking(self):
        self._state = "running"
        self.state_label.setText("Running")
        self._refresh()

    def stop_tracking(self):
        self._state = "stopped"
        self.state_label.setText("Stopped")
        self._refresh()

    def pause_tracking(self):
        if self._state == "running":
            self._state = "paused"
            self.state_label.setText("Paused")
        self._refresh()

    def resume_tracking(self):
        if self._state == "paused":
            self._state = "running"
            self.state_label.setText("Running")
        self._refresh()

    def _refresh(self):
        self.start_button.setEnabled(self._state == "stopped")
        self.stop_button.setEnabled(self._state != "stopped")
        self.pause_button.setEnabled(self._state == "running")
        self.resume_button.setEnabled(self._state == "paused")


def create_tracking_controls(parent=None):
    return TrackingControls(parent)
