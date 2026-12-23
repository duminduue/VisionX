"""Tests for the VisionX text-to-speech wrapper."""

from app.voice.text_to_speech import TextToSpeech


def test_speak_calls_configured_engine():
    spoken = []
    result = TextToSpeech(speak_callable=spoken.append).speak("Hello")

    assert result.success
    assert result.text == "Hello"
    assert spoken == ["Hello"]


def test_speak_strips_surrounding_whitespace():
    spoken = []
    result = TextToSpeech(speak_callable=spoken.append).speak("  Ready  ")

    assert result.success
    assert spoken == ["Ready"]


def test_empty_text_is_rejected():
    result = TextToSpeech(speak_callable=lambda text: None).speak("  ")

    assert not result.success
    assert "empty" in result.message.lower()


def test_disabled_speech_does_not_call_engine():
    spoken = []
    result = TextToSpeech(speak_callable=spoken.append, enabled=False).speak("Hello")

    assert not result.success
    assert spoken == []
    assert "disabled" in result.message.lower()


def test_missing_engine_returns_error():
    result = TextToSpeech().speak("Hello")

    assert not result.success
    assert "no speech engine" in result.message.lower()


def test_engine_runtime_error_is_reported():
    def fail(text):
        raise RuntimeError("audio device unavailable")

    result = TextToSpeech(speak_callable=fail).speak("Hello")

    assert not result.success
    assert "audio device unavailable" in result.message


def test_engine_value_error_is_reported():
    def fail(text):
        raise ValueError("unsupported voice")

    result = TextToSpeech(speak_callable=fail).speak("Hello")

    assert not result.success
    assert "unsupported voice" in result.message


def test_feedback_can_be_enabled_and_disabled():
    speech = TextToSpeech(speak_callable=lambda text: None, enabled=False)
    speech.set_enabled(True)

    assert speech.enabled
    assert speech.speak("Enabled").success

    speech.set_enabled(False)
    assert not speech.speak("Disabled").success
