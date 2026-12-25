"""Voice assistant UI panel for VisionX."""

from __future__ import annotations


def create_voice_assistant_panel(parent=None):
    """Create a voice panel with listening state, transcript, and response status."""
    try:
        from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton
    except ImportError as exc:
        raise RuntimeError("PySide6 is required for the voice assistant panel.") from exc

    class VoiceAssistantPanel(QWidget):
        def __init__(self, parent=None):
            super().__init__(parent)
            self.setObjectName("voiceAssistantPanel")
            layout = QVBoxLayout(self)
            self.status_label = QLabel("Voice assistant: idle")
            self.status_label.setObjectName("voiceAssistantStatus")
            self.transcript_label = QLabel("Recognized command: —")
            self.transcript_label.setObjectName("voiceTranscript")
            self.response_label = QLabel("Assistant response: waiting")
            self.response_label.setObjectName("voiceResponse")
            self.listen_button = QPushButton("Start Listening")
            self.listen_button.setObjectName("voiceListenButton")
            self.listen_button.setCheckable(True)
            self.listen_button.toggled.connect(self._on_listening_toggled)
            layout.addWidget(self.status_label)
            layout.addWidget(self.transcript_label)
            layout.addWidget(self.response_label)
            layout.addWidget(self.listen_button)

        def _on_listening_toggled(self, listening: bool):
            self.status_label.setText(
                "Voice assistant: listening" if listening else "Voice assistant: idle"
            )
            self.listen_button.setText("Stop Listening" if listening else "Start Listening")

        def set_transcript(self, text: str):
            self.transcript_label.setText(f"Recognized command: {text or '—'}")

        def set_response(self, text: str):
            self.response_label.setText(f"Assistant response: {text or 'waiting'}")

        def set_error(self, message: str):
            # Keep the error visible while resetting the listening toggle.
            self.listen_button.blockSignals(True)
            self.listen_button.setChecked(False)
            self.listen_button.setText("Start Listening")
            self.listen_button.blockSignals(False)
            self.status_label.setText(f"Voice assistant error: {message}")

    return VoiceAssistantPanel(parent)
