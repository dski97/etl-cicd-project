"""
staffing_classifier.py — Staffing Level Classifier Transformer
===============================================================
Classifies fire station staffing levels based on staff counts.
"""


class StaffingClassifier:
    """Add staffing_level labels derived from a staff count field."""

    def __init__(
        self,
        field: str = "staff_count",
        target_field: str = "staffing_level",
        high_threshold: float = 40,
        medium_threshold: float = 25,
    ):
        if high_threshold < medium_threshold:
            raise ValueError(
                "high_threshold must be greater than medium_threshold"
            )
        self.field = field
        self.target_field = target_field
        self.high_threshold = high_threshold
        self.medium_threshold = medium_threshold

    @staticmethod
    def _to_number(value):
        """Best-effort conversion to float; returns None if it fails."""
        try:
            return float(value)
        except (TypeError, ValueError):
            return None

    def _classify(self, count: float | None) -> str:
        """Return the staffing level label for a numeric count."""
        if count is None:
            return "low"
        if count >= self.high_threshold:
            return "high"
        if count >= self.medium_threshold:
            return "medium"
        return "low"

    def transform(self, features: list[dict]) -> list[dict]:
        """Annotate each feature with a staffing_level value."""
        for feature in features:
            count = self._to_number(feature.get(self.field))
            feature[self.target_field] = self._classify(count)
        return features
