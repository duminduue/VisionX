"""Tests for VisionX voice assistant panel."""

import pytest

pytest.importorskip("PySide6")
from PySide6.QtWidgets import QApplication, QWidget, QPushButton, QLabel

from app.ui.voice_assistant_panel import create_voice_assistant_panel


@pytest.fixture(scope="module")
def app():
    instance = QApplication.instance() or QApplication([])
    yield instance


def test_returns_widget(app):
    assert isinstance(create_voice_assistant_panel(), QWidget)


def test_has_object_name(app):
    assert create_voice_assistant_panel().objectName() == "voiceAssistantPanel"


def test_initial_status_idle(app):
    assert create_voice_assistant_panel().status_label.text() == "Voice assistant: idle"


def test_has_listen_button(app):
    assert isinstance(create_voice_assistant_panel().listen_button, QPushButton)


def test_button_toggles_listening_state(app):
    panel = create_voice_assistant_panel()
    panel.listen_button.setChecked(True)
    assert panel.status_label.text() == "Voice assistant: listening"
    assert panel.listen_button.text() == "Stop Listening"
    panel.listen_button.setChecked(False)
    assert panel.status_label.text() == "Voice assistant: idle"


def test_updates_transcript(app):
    panel = create_voice_assistant_panel()
    panel.set_transcript("open browser")
    assert panel.transcript_label.text() == "Recognized command: open browser"


def test_empty_transcript_placeholder(app):
    panel = create_voice_assistant_panel()
    panel.set_transcript("")
    assert panel.transcript_label.text() == "Recognized command: —"


def test_updates_response(app):
    panel = create_voice_assistant_panel()
    panel.set_response("Browser opened")
    assert panel.response_label.text() == "Assistant response: Browser opened"


def test_error_displays_and_stops_listening(app):
    panel = create_voice_assistant_panel()
    panel.listen_button.setChecked(True)
    panel.set_error("Microphone unavailable")
    assert panel.status_label.text() == "Voice assistant error: Microphone unavailable"
    assert not panel.listen_button.isChecked()
