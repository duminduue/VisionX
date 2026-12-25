"""Tests for VisionX integration testing harness."""

from app.core.integration_test_harness import IntegrationTestHarness


def test_harness_records_successful_check():
    harness = IntegrationTestHarness()
    result = harness.run_check("component", lambda: "ok")
    assert result.passed
    assert result.outputs["output"] == "ok"


def test_harness_captures_failed_check_without_crashing():
    harness = IntegrationTestHarness()
    result = harness.run_check("broken", lambda: 1 / 0)
    assert not result.passed
    assert "ZeroDivisionError" in result.details


def test_summary_counts_passes_and_failures():
    harness = IntegrationTestHarness()
    harness.run_check("pass", lambda: True)
    harness.run_check("fail", lambda: (_ for _ in ()).throw(RuntimeError("fail")))
    assert harness.summary() == {"total": 2, "passed": 1, "failed": 1, "success": False}


def test_empty_harness_summary_is_successful():
    assert IntegrationTestHarness().summary() == {
        "total": 0, "passed": 0, "failed": 0, "success": True
    }


def test_harness_accepts_arguments_and_kwargs():
    harness = IntegrationTestHarness()
    result = harness.run_check("sum", lambda a, b=0: a + b, 2, b=3)
    assert result.outputs["output"] == 5


def test_harness_rejects_empty_check_name():
    import pytest
    with pytest.raises(ValueError):
        IntegrationTestHarness().run_check(" ", lambda: None)


def test_reset_clears_recorded_results():
    harness = IntegrationTestHarness()
    harness.run_check("one", lambda: None)
    harness.reset()
    assert harness.results == []
    assert harness.summary()["total"] == 0


def test_multiple_checks_keep_individual_results():
    harness = IntegrationTestHarness()
    harness.run_check("first", lambda: 1)
    harness.run_check("second", lambda: 2)
    assert [item.name for item in harness.results] == ["first", "second"]
