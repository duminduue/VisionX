"""Sanity checks for local AI model evaluation documentation."""

from pathlib import Path


def test_evaluation_document_exists():
    assert Path("docs/local_ai_model_evaluation.md").exists()


def test_document_preserves_rule_based_fallback():
    content = Path("docs/local_ai_model_evaluation.md").read_text(encoding="utf-8")
    assert "deterministic command pipeline" in content
    assert "safety fallback" in content


def test_document_does_not_claim_benchmarks_were_run():
    content = Path("docs/local_ai_model_evaluation.md").read_text(encoding="utf-8")
    assert "No model has been installed, benchmarked, or integrated" in content


def test_document_includes_evaluation_criteria():
    content = Path("docs/local_ai_model_evaluation.md").read_text(encoding="utf-8")
    assert "response latency" in content
    assert "Intent accuracy" in content
    assert "False-positive action rate" in content


def test_document_recommends_optional_model_architecture():
    content = Path("docs/local_ai_model_evaluation.md").read_text(encoding="utf-8")
    assert "provider interface" in content
    assert "optional local model inference" in content


def test_document_mentions_resource_tradeoffs():
    content = Path("docs/local_ai_model_evaluation.md").read_text(encoding="utf-8")
    assert "memory/CPU/GPU needs" in content


def test_document_mentions_privacy():
    content = Path("docs/local_ai_model_evaluation.md").read_text(encoding="utf-8")
    assert "Privacy" in content
    assert "remains local" in content


def test_document_has_recommendation():
    content = Path("docs/local_ai_model_evaluation.md").read_text(encoding="utf-8")
    assert "Recommended architecture" in content
    assert "Recommendation" in content
