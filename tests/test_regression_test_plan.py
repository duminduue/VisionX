"""Tests for the VisionX final regression test plan."""

import pytest
from app.core.regression_test_plan import RegressionTestPlan


def test_records_passed_regression_test():
    assert RegressionTestPlan().record_test("core_unit_tests", True)["passed"]


def test_rejects_blank_test_name():
    with pytest.raises(ValueError):
        RegressionTestPlan().record_test("", True)


def test_missing_tests_are_reported():
    assert "core_unit_tests" in RegressionTestPlan().missing_tests()


def test_failed_tests_are_reported():
    plan = RegressionTestPlan()
    plan.record_test("core_unit_tests", False)
    assert plan.failed_tests() == ["core_unit_tests"]


def test_summary_counts_test_results():
    plan = RegressionTestPlan()
    plan.record_test("core_unit_tests", True)
    plan.record_test("ui_component_tests", False)
    summary = plan.summary()
    assert summary["required_tests"] == len(plan.REQUIRED_TESTS)
    assert summary["passed_required_tests"] == 1
    assert summary["failed_tests"] == ["ui_component_tests"]


def test_suite_complete_when_all_required_tests_pass():
    plan = RegressionTestPlan()
    for name in plan.REQUIRED_TESTS:
        plan.record_test(name, True)
    assert plan.summary()["regression_suite_complete"] is True


def test_missing_test_prevents_complete_status():
    plan = RegressionTestPlan()
    for name in plan.REQUIRED_TESTS[:-1]:
        plan.record_test(name, True)
    assert plan.summary()["regression_suite_complete"] is False


def test_failed_test_prevents_complete_status():
    plan = RegressionTestPlan()
    for name in plan.REQUIRED_TESTS:
        plan.record_test(name, name != "voice_assistant_tests")
    assert plan.summary()["regression_suite_complete"] is False


def test_details_are_converted_to_text():
    plan = RegressionTestPlan()
    plan.record_test("core_unit_tests", True, details=9)
    assert plan.results["core_unit_tests"]["details"] == "9"


def test_reset_clears_regression_results():
    plan = RegressionTestPlan()
    plan.record_test("core_unit_tests", True)
    plan.reset()
    assert plan.summary()["passed_required_tests"] == 0
