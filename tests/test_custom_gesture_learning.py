"""Tests for VisionX custom gesture learning."""

import pytest
from app.ai.custom_gesture_learning import CustomGestureLearner


@pytest.fixture
def learner():
    return CustomGestureLearner()


def test_learns_named_template(learner):
    template = learner.learn("wave", [0.1, 0.2, 0.3])
    assert template.name == "wave"
    assert learner.names() == ("wave",)


def test_classifies_near_template(learner):
    learner.learn("wave", [0.1, 0.2, 0.3])
    assert learner.classify([0.11, 0.19, 0.31]) == "wave"


def test_rejects_distant_features(learner):
    learner.learn("wave", [0, 0, 0])
    assert learner.classify([1, 1, 1]) is None


def test_handles_dimension_mismatch(learner):
    learner.learn("wave", [0, 1])
    assert learner.classify([0, 1, 2]) is None


def test_overwrites_same_name_template(learner):
    learner.learn("wave", [0, 0])
    learner.learn("wave", [1, 1])
    assert learner.classify([1, 1]) == "wave"


def test_rejects_empty_name(learner):
    with pytest.raises(ValueError):
        learner.learn(" ", [0, 1])


def test_rejects_empty_features(learner):
    with pytest.raises(ValueError):
        learner.learn("wave", [])


def test_rejects_non_finite_features(learner):
    with pytest.raises(ValueError):
        learner.learn("wave", [float("nan")])
