"""Unit tests for VisionX lightweight performance profiling."""

import pytest
from app.core.performance_profiler import PerformanceProfiler


def test_record_and_summary_timing_samples():
    profiler = PerformanceProfiler()
    profiler.record("frame", 0.01)
    profiler.record("frame", 0.03)
    summary = profiler.summary("frame")
    assert summary["count"] == 2
    assert summary["mean_seconds"] == pytest.approx(0.02)
    assert summary["min_seconds"] == 0.01
    assert summary["max_seconds"] == 0.03


def test_unknown_operation_has_no_summary():
    assert PerformanceProfiler().summary("missing") is None


def test_operations_lists_recorded_names():
    profiler = PerformanceProfiler()
    profiler.record("voice", 0.1)
    profiler.record("frame", 0.02)
    assert profiler.operations() == ["frame", "voice"]


def test_sample_history_is_bounded():
    profiler = PerformanceProfiler(max_samples=2)
    for value in (0.1, 0.2, 0.3):
        profiler.record("frame", value)
    summary = profiler.summary("frame")
    assert summary["count"] == 2
    assert summary["min_seconds"] == 0.2


def test_context_manager_records_elapsed_time():
    profiler = PerformanceProfiler()
    with profiler.measure("work"):
        sum(range(100))
    assert profiler.summary("work")["count"] == 1
    assert profiler.summary("work")["max_seconds"] >= 0


def test_context_manager_records_when_operation_raises():
    profiler = PerformanceProfiler()
    with pytest.raises(RuntimeError):
        with profiler.measure("failing"):
            raise RuntimeError("expected")
    assert profiler.summary("failing")["count"] == 1


def test_clear_one_operation():
    profiler = PerformanceProfiler()
    profiler.record("frame", 0.01)
    profiler.record("voice", 0.02)
    profiler.clear("frame")
    assert profiler.summary("frame") is None
    assert profiler.summary("voice")["count"] == 1


def test_clear_all_operations():
    profiler = PerformanceProfiler()
    profiler.record("frame", 0.01)
    profiler.clear()
    assert profiler.operations() == []


def test_rejects_invalid_sample_limit():
    with pytest.raises(ValueError):
        PerformanceProfiler(max_samples=0)


def test_rejects_empty_operation_name():
    with pytest.raises(ValueError):
        PerformanceProfiler().record(" ", 0.01)


def test_rejects_negative_elapsed_time():
    with pytest.raises(ValueError):
        PerformanceProfiler().record("frame", -0.1)
