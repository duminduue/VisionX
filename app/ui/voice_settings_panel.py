"""Voice command settings panel for VisionX."""

from __future__ import annotations


def create_voice_settings_panel(parent=None):
    """Create controls for recognition language, activation phrase, and feedback."""
    try:
        from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QComboBox, QLineEdit, QCheckBox, QSlider
        from PySide6.QtCore import Qt
    except ImportError as exc:
        raise RuntimeError("PySide6 is required for voice command settings.") from exc

    class VoiceSettingsPanel(QWidget):
        LANGUAGES = ("English", "Sinhala")

        def __init__(self, parent=None):
            super().__init__(parent)
            self.setObjectName("voiceSettingsPanel")
            layout = QVBoxLayout(self)
            layout.addWidget(QLabel("Recognition Language"))
            self.language_combo = QComboBox()
            self.language_combo.setObjectName("voiceLanguage")
            self.language_combo.addItems(self.LANGUAGES)
            layout.addWidget(self.language_combo)
            layout.addWidget(QLabel("Activation Phrase"))
            self.activation_phrase = QLineEdit("Hey VisionX")
            self.activation_phrase.setObjectName("voiceActivationPhrase")
            layout.addWidget(self.activation_phrase)
            self.tts_enabled = QCheckBox("Enable spoken assistant feedback")
            self.tts_enabled.setObjectName("voiceTTS")
            self.tts_enabled.setChecked(True)
            layout.addWidget(self.tts_enabled)
            layout.addWidget(QLabel("Recognition sensitivity"))
            self.sensitivity = QSlider(Qt.Orientation.Horizontal)
            self.sensitivity.setObjectName("voiceSensitivity")
            self.sensitivity.setRange(1, 100)
            self.sensitivity.setValue(70)
            layout.addWidget(self.sensitivity)

        def get_settings(self) -> dict:
            return {
                "language": self.language_combo.currentText(),
                "activation_phrase": self.activation_phrase.text().strip(),
                "tts_enabled": self.tts_enabled.isChecked(),
                "sensitivity": self.sensitivity.value(),
            }

        def set_settings(self, settings: dict):
            language = settings.get("language", "English")
            phrase = str(settings.get("activation_phrase", "Hey VisionX")).strip()
            sensitivity = int(settings.get("sensitivity", 70))
            if language not in self.LANGUAGES:
                raise ValueError("Unsupported recognition language")
            if not phrase:
                raise ValueError("Activation phrase cannot be empty")
            if not 1 <= sensitivity <= 100:
                raise ValueError("Sensitivity must be between 1 and 100")
            self.language_combo.setCurrentText(language)
            self.activation_phrase.setText(phrase)
            self.tts_enabled.setChecked(bool(settings.get("tts_enabled", True)))
            self.sensitivity.setValue(sensitivity)

    return VoiceSettingsPanel(parent)
