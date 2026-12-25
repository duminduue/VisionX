"""Tests for model inference diagnostics."""

import pytest
from app.core.model_inference_diagnostics import ModelInferenceDiagnostics


def test_records_inference_duration_and_batch_size():
    result = ModelInferenceDiagnostics().record_inference(5.5, batch_size=4)
    assert result["inference_ms"] == 5.5
    assert result["batch_size"] == 4


def test_negative_inference_duration_is_rejected():
    with pytest.raises(ValueError):
        ModelInferenceDiagnostics().record_inference(-1)


def test_zero_batch_size_is_rejected():
    with pytest.raises(ValueError):
        ModelInferenceDiagnostics().record_inference(2, batch_size=0)


def test_timer_calls_model_and_returns_output():
    diagnostics = ModelInferenceDiagnostics()
    output, elapsed = diagnostics.infer_with_timer(lambda inputs: inputs * 2, 3)
    assert output == 6
    assert elapsed >= 0
    assert diagnostics.summary()["sample_count"] == 1


def test_summary_calculates_mean_min_and_max_inference_time():
    diagnostics = ModelInferenceDiagnostics()
    diagnostics.record_inference(4)
    diagnostics.record_inference(8)
    summary = diagnostics.summary()
    assert summary["mean_inference_ms"] == 6
    assert summary["min_inference_ms"] == 4
    assert summary["max_inference_ms"] == 8


def test_summary_counts_items_inferred():
    diagnostics = ModelInferenceDiagnostics()
    diagnostics.record_inference(2, batch_size=3)
    diagnostics.record_inference(4, batch_size=5)
    assert diagnostics.summary()["total_items_inferred"] == 8


def test_empty_summary_returns_zero_metrics():
    summary = ModelInferenceDiagnostics().summary()
    assert summary["sample_count"] == 0
    assert summary["mean_inference_ms"] == 0.0


def test_reset_clears_inference_history():
    diagnostics = ModelInferenceDiagnostics()
    diagnostics.record_inference(3, batch_size=2)
    diagnostics.reset()
    assert diagnostics.summary()["sample_count"] == 0
    assert diagnostics.summary()["total_items_inferred"] == 0


def test_factory_returns_diagnostics_instance():
    from app.core.model_inference_diagnostics import create_model_inference_diagnostics
    assert isinstance(create_model_inference_diagnostics(), ModelInferenceDiagnostics)
