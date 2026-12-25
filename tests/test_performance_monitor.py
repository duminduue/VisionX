"""Tests for VisionX performance monitoring dashboard."""

import pytest

pytest.importorskip("PySide6")
from PySide6.QtWidgets import QApplication, QWidget, QLabel

from app.ui.performance_monitor import PerformanceMonitor


@pytest.fixture(scope="module")
def app():
    instance = QApplication.instance() or QApplication([])
    yield instance


def test_returns_widget(app):
    panel = PerformanceMonitor()
    assert isinstance(panel, QWidget)


def test_object_name(app):
    panel = PerformanceMonitor()
    assert panel.objectName() == "performanceMonitor"


def test_metric_labels_exist(app):
    panel = PerformanceMonitor()
    assert isinstance(panel.fps_value, QLabel)
    assert isinstance(panel.cpu_value, QLabel)
    assert isinstance(panel.memory_value, QLabel)


def test_initial_state(app):
    panel = PerformanceMonitor()
    assert panel.fps_value.text() == "--"
    assert panel.cpu_value.text() == "--"
    assert panel.memory_value.text() == "--"
    assert panel.status_value.text() == "Waiting for metrics"


def test_updates_all_metrics(app):
    panel = PerformanceMonitor()
    panel.update_metrics(fps=59.94, cpu_percent=42.5, memory_percent=67)
    assert panel.fps_value.text() == "59.9"
    assert panel.cpu_value.text() == "42.5%"
    assert panel.memory_value.text() == "67.0%"
    assert panel.status_value.text() == "Metrics updated"


def test_updates_partial_metrics(app):
    panel = PerformanceMonitor()
    panel.update_metrics(fps=30)
    assert panel.fps_value.text() == "30.0"
    assert panel.cpu_value.text() == "--"
    assert panel.memory_value.text() == "--"


def test_clamps_percentages(app):
    panel = PerformanceMonitor()
    panel.update_metrics(cpu_percent=130, memory_percent=-5)
    assert panel.cpu_value.text() == "100.0%"
    assert panel.memory_value.text() == "0.0%"


def test_clamps_negative_fps(app):
    panel = PerformanceMonitor()
    panel.update_metrics(fps=-3)
    assert panel.fps_value.text() == "0.0"
