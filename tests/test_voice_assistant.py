"""Integration tests for the VisionX voice command pipeline."""

from app.voice.voice_assistant import VoiceAssistant


def test_transcript_processes_classifies_and_dispatches_command():
    calls = []
    assistant = VoiceAssistant(action_handlers={"screenshot": lambda command: calls.append(command)})

    result = assistant.process_transcript("take screenshot")

    assert result.success
    assert result.transcript == "take screenshot"
    assert result.intent == "screenshot"
    assert calls


def test_empty_transcript_returns_error():
    result = VoiceAssistant().process_transcript("   ")

    assert not result.success
    assert result.error_code == "empty_transcription"


def test_unknown_command_returns_error_without_dispatch():
    calls = []
    assistant = VoiceAssistant(action_handlers={"screenshot": lambda command: calls.append(command)})

    result = assistant.process_transcript("say something random")

    assert not result.success
    assert result.error_code == "unknown_command"
    assert calls == []


def test_missing_action_handler_returns_error():
    result = VoiceAssistant().process_transcript("take screenshot")

    assert not result.success
    assert result.error_code == "command_execution_failed"
    assert "no action handler" in result.message.lower()


def test_action_handler_failure_returns_error():
    def fail(command):
        raise RuntimeError("desktop action failed")

    assistant = VoiceAssistant(action_handlers={"screenshot": fail})
    result = assistant.process_transcript("take screenshot")

    assert not result.success
    assert result.error_code == "command_execution_failed"


def test_handler_receives_processed_command():
    received = []
    assistant = VoiceAssistant(action_handlers={"scroll_down": received.append})

    result = assistant.process_transcript("scroll down")

    assert result.success
    assert len(received) == 1
    assert received[0].intent == "scroll_down"


def test_launch_command_dispatches_to_matching_handler():
    calls = []
    assistant = VoiceAssistant(action_handlers={"launch_app": lambda command: calls.append(command)})

    result = assistant.process_transcript("launch notepad")

    assert result.success
    assert result.intent == "launch_app"
    assert calls


def test_success_result_contains_command_category():
    assistant = VoiceAssistant(action_handlers={"navigate_back": lambda command: None})

    result = assistant.process_transcript("go back")

    assert result.success
    assert result.category == "navigation"
