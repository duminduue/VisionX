"""Select a preferred VisionX interaction modality using availability and confidence."""

from __future__ import annotations

import math


class IntelligentInteractionSelector:
    DEFAULT_PRIORITY = ("voice", "gesture", "eye")

    def __init__(self, confidence_threshold=0.6, priority=None):
        threshold = float(confidence_threshold)
        if not math.isfinite(threshold) or not 0.0 <= threshold <= 1.0:
            raise ValueError("confidence_threshold must be between 0 and 1")
        self.confidence_threshold = threshold
        self.priority = tuple(priority or self.DEFAULT_PRIORITY)

    def select(self, candidates):
        """Candidates map modality names to {'available': bool, 'confidence': float}."""
        for modality in self.priority:
            candidate = candidates.get(modality)
            if not candidate or not candidate.get("available", False):
                continue
            try:
                confidence = float(candidate.get("confidence", 0.0))
            except (TypeError, ValueError):
                continue
            if math.isfinite(confidence) and confidence >= self.confidence_threshold:
                return modality
        return None


def create_interaction_selector(**kwargs):
    return IntelligentInteractionSelector(**kwargs)
