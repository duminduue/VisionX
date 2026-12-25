"""Natural-language command processing for VisionX V4.0."""

from __future__ import annotations

import re
from app.ai.command_interpreter import AICommandInterpretationEngine, InterpretedCommand


class NaturalLanguageCommandProcessor:
    """Normalize spoken/text commands and delegate intent recognition."""

    def __init__(self, engine=None):
        self.engine = engine or AICommandInterpretationEngine()

    def process(self, utterance: str) -> InterpretedCommand:
        if not isinstance(utterance, str):
            raise TypeError("utterance must be a string")
        cleaned = re.sub(r"[.!?]+$", "", utterance.strip())
        cleaned = re.sub(r"^(hey\s+visionx|visionx)[:,\s]+", "", cleaned, flags=re.I)
        return self.engine.interpret(cleaned)

    def process_many(self, utterances):
        return [self.process(text) for text in utterances]


def create_natural_language_processor(engine=None):
    return NaturalLanguageCommandProcessor(engine)
