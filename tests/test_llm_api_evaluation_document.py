"""Sanity checks for the VisionX LLM API evaluation document."""

from pathlib import Path


def test_evaluation_document_exists():
    assert Path("docs/llm_api_integration_evaluation.md").exists()


def test_document_marks_cloud_llm_as_optional():
    content = Path("docs/llm_api_integration_evaluation.md").read_text(encoding="utf-8")
    assert "opt-in" in content
    assert "not a required dependency" in content


def test_document_includes_api_key_safety():
    content = Path("docs/llm_api_integration_evaluation.md").read_text(encoding="utf-8")
    assert "API credentials outside source control" in content


def test_document_includes_privacy_and_consent():
    content = Path("docs/llm_api_integration_evaluation.md").read_text(encoding="utf-8")
    assert "privacy disclosure and user consent" in content


def test_document_requires_validation_before_execution():
    content = Path("docs/llm_api_integration_evaluation.md").read_text(encoding="utf-8")
    assert "Validate proposed intents" in content
    assert "confidence threshold" in content


def test_document_has_offline_fallback():
    content = Path("docs/llm_api_integration_evaluation.md").read_text(encoding="utf-8")
    assert "existing local command interpreter" in content


def test_document_includes_cost_and_latency_evaluation():
    content = Path("docs/llm_api_integration_evaluation.md").read_text(encoding="utf-8")
    assert "Response latency" in content
    assert "Cost per request" in content


def test_document_does_not_claim_live_integration():
    content = Path("docs/llm_api_integration_evaluation.md").read_text(encoding="utf-8")
    assert "no cloud LLM has been integrated" in content
