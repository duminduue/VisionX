"""Performance monitoring dashboard widgets for VisionX."""

from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout, QGridLayout


class PerformanceMonitor(QWidget):
    """Simple dashboard displaying caller-supplied runtime performance metrics."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("performanceMonitor")
        self.setWindowTitle("Performance Monitor")

        self.fps_value = QLabel("--")
        self.cpu_value = QLabel("--")
        self.memory_value = QLabel("--")
        self.status_value = QLabel("Waiting for metrics")
        for label in (self.fps_value, self.cpu_value, self.memory_value):
            label.setAlignment(__import__("PySide6.QtCore", fromlist=["Qt"]).Qt.AlignmentFlag.AlignCenter)

        grid = QGridLayout()
        grid.addWidget(QLabel("FPS"), 0, 0)
        grid.addWidget(self.fps_value, 0, 1)
        grid.addWidget(QLabel("CPU Usage"), 1, 0)
        grid.addWidget(self.cpu_value, 1, 1)
        grid.addWidget(QLabel("Memory Usage"), 2, 0)
        grid.addWidget(self.memory_value, 2, 1)

        layout = QVBoxLayout(self)
        layout.addLayout(grid)
        layout.addWidget(self.status_value)

    def update_metrics(self, fps=None, cpu_percent=None, memory_percent=None):
        """Update the dashboard with optional numeric values."""
        if fps is not None:
            self.fps_value.setText(f"{max(0.0, float(fps)):.1f}")
        if cpu_percent is not None:
            self.cpu_value.setText(f"{min(100.0, max(0.0, float(cpu_percent))):.1f}%")
        if memory_percent is not None:
            self.memory_value.setText(f"{min(100.0, max(0.0, float(memory_percent))):.1f}%")
        self.status_value.setText("Metrics updated")
