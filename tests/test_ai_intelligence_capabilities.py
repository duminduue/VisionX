"""Phase 08 AI intelligence integration checks using the actual public APIs."""

from app.ai.command_interpreter import AICommandInterpretationEngine
from app.ai.natural_language_processor import NaturalLanguageCommandProcessor
from app.ai.context_manager import ContextAwareCommandInterpreter
from app.ai.custom_gesture_learning import CustomGestureLearner
from app.ai.gesture_personalization import GesturePersonalization
from app.ai.user_profiles import UserProfileManager
from app.ai.adaptive_sensitivity import AdaptiveSensitivity
from app.ai.intelligent_interaction_selector import IntelligentInteractionSelector
from app.ai.command_suggestions import CommandSuggestionEngine
from app.ai.custom_commands import CustomCommandRegistry
from app.ai.command_confidence import CommandConfidenceEvaluator
from app.ai.error_recovery import IntelligentErrorRecovery
from app.ai.optional_ai_assistant import OptionalAIAssistant


def test_command_interpreter_still_handles_known_command():
    result = AICommandInterpretationEngine().interpret("open notepad")
    assert result.intent == "launch_app"
    assert result.target == "notepad"


def test_natural_language_processor_still_processes_phrase():
    result = NaturalLanguageCommandProcessor().process("Hey VisionX, open Notepad")
    assert result.intent == "launch_app"
    assert result.target == "notepad"


def test_context_interpreter_resolves_active_application():
    interpreter = ContextAwareCommandInterpreter()
    interpreter.update_context(active_application="Notepad")
    assert interpreter.resolve_target("that app") == "Notepad"


def test_custom_gesture_learning_and_personalization_work_together():
    learner = CustomGestureLearner()
    learner.learn("wave", [0.1, 0.2])
    gesture = learner.classify([0.1, 0.2])
    profiles = GesturePersonalization()
    profiles.set_action("user1", gesture, "open_menu")
    assert profiles.get_action("user1", "wave") == "open_menu"


def test_user_profile_and_adaptive_sensitivity_coexist():
    profiles = UserProfileManager()
    profiles.create_profile("user1")
    profiles.update_preference("user1", "sensitivity", 1.0)
    updated = AdaptiveSensitivity().update(0.2)
    assert updated > profiles.get_profile("user1").preferences["sensitivity"]


def test_selector_and_confidence_evaluator_agree_on_qualified_input():
    selector = IntelligentInteractionSelector(confidence_threshold=0.7)
    evaluator = CommandConfidenceEvaluator(threshold=0.7)
    score = 0.85
    assert evaluator.is_confident(score)
    assert selector.select({"voice": {"available": True, "confidence": score}}) == "voice"


def test_custom_commands_and_suggestions_are_available():
    registry = CustomCommandRegistry()
    registry.add("start my mode", "start_tracking")
    suggestions = CommandSuggestionEngine()
    suggestions.set_suggestions("custom", ["start my mode"])
    assert registry.resolve(suggestions.suggest("custom")[0]) == "start_tracking"


def test_confidence_rejection_pairs_with_error_recovery():
    evaluator = CommandConfidenceEvaluator()
    recovery = IntelligentErrorRecovery()
    if not evaluator.is_confident(0.2):
        assert recovery.recover("low_confidence") == "ask_for_confirmation"


def test_optional_assistant_defaults_to_safe_disabled_state():
    result = OptionalAIAssistant().interpret("open notepad")
    assert result["status"] == "unavailable"


def test_unknown_command_has_safe_confidence_rejection():
    assert CommandConfidenceEvaluator().decision(float("nan")) == "reject"
