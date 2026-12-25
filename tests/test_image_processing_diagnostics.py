"""Tests for image processing performance diagnostics."""

import pytest
from app.core.image_processing_diagnostics import ImageProcessingDiagnostics


class FakeFrame:
    shape = (480, 640, 3)


def test_records_processing_duration():
    result = ImageProcessingDiagnostics().record_processing_time(4.25)
    assert result["processing_ms"] == 4.25


def test_negative_processing_duration_is_rejected():
    with pytest.raises(ValueError):
        ImageProcessingDiagnostics().record_processing_time(-1)


def test_records_valid_frame_shape():
    result = ImageProcessingDiagnostics().record_frame(FakeFrame())
    assert result["valid"]
    assert result["shape"] == (480, 640, 3)


def test_invalid_frame_shape_is_rejected():
    with pytest.raises(ValueError):
        ImageProcessingDiagnostics().record_frame(object())


def test_timer_runs_processor_and_returns_result():
    diagnostics = ImageProcessingDiagnostics()
    result, elapsed = diagnostics.process_with_timer(lambda frame: frame + 1, 2)
    assert result == 3
    assert elapsed >= 0
    assert diagnostics.summary()["sample_count"] == 1


def test_summary_calculates_mean_and_bounds():
    diagnostics = ImageProcessingDiagnostics()
    diagnostics.record_processing_time(2)
    diagnostics.record_processing_time(6)
    summary = diagnostics.summary()
    assert summary["mean_processing_ms"] == 4
    assert summary["min_processing_ms"] == 2
    assert summary["max_processing_ms"] == 6


def test_summary_counts_recorded_frames():
    diagnostics = ImageProcessingDiagnostics()
    diagnostics.record_frame(FakeFrame())
    assert diagnostics.summary()["frames_recorded"] == 1


def test_reset_clears_timing_and_frame_history():
    diagnostics = ImageProcessingDiagnostics()
    diagnostics.record_processing_time(2)
    diagnostics.record_frame(FakeFrame())
    diagnostics.reset()
    assert diagnostics.summary()["sample_count"] == 0
    assert diagnostics.summary()["frames_recorded"] == 0


def test_factory_returns_diagnostics_instance():
    from app.core.image_processing_diagnostics import create_image_processing_diagnostics
    assert isinstance(create_image_processing_diagnostics(), ImageProcessingDiagnostics)
