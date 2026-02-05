"""
test_transformers.py — Tests for Transformer components
=========================================================
These tests validate data transformation logic.
"""

import pytest

from src.transformers.filter_transformer import FilterTransformer
from src.transformers.attribute_mapper import AttributeMapper
from src.transformers.staffing_classifier import StaffingClassifier


class TestFilterTransformer:
    """Tests for the Filter Transformer."""

    @pytest.fixture
    def sample_features(self):
        return [
            {"name": "Station A", "type": "career", "staff": "40"},
            {"name": "Station B", "type": "volunteer", "staff": "15"},
            {"name": "Station C", "type": "career", "staff": "55"},
            {"name": "Station D", "type": "combination", "staff": "28"},
        ]

    def test_equals_filter(self, sample_features):
        """Test filtering with equals operator."""
        tf = FilterTransformer(
            field="type", operator="equals", value="career"
        )
        result = tf.transform(sample_features)
        assert len(result) == 2
        assert all(f["type"] == "career" for f in result)

    def test_in_filter(self, sample_features):
        """Test filtering with 'in' operator (list of values)."""
        tf = FilterTransformer(
            field="type",
            operator="in",
            value=["career", "combination"],
        )
        result = tf.transform(sample_features)
        assert len(result) == 3

    def test_greater_than_filter(self, sample_features):
        """Test numeric greater_than filter."""
        tf = FilterTransformer(
            field="staff", operator="greater_than", value="30"
        )
        result = tf.transform(sample_features)
        assert len(result) == 2

    def test_unknown_operator_raises(self):
        """Test that an invalid operator raises ValueError."""
        with pytest.raises(ValueError, match="Unknown operator"):
            FilterTransformer(
                field="type", operator="banana", value="career"
            )

    def test_missing_field_excluded(self):
        """Features missing the target field should be excluded."""
        features = [
            {"name": "A", "type": "career"},
            {"name": "B"},  # no 'type' field
        ]
        tf = FilterTransformer(
            field="type", operator="equals", value="career"
        )
        result = tf.transform(features)
        assert len(result) == 1


class TestAttributeMapper:
    """Tests for the Attribute Mapper Transformer."""

    def test_renames_fields(self):
        """Test basic field renaming."""
        features = [
            {"station_id": "1", "name": "HQ", "extra": "val"}
        ]
        mapper = AttributeMapper(
            mapping={"station_id": "id", "name": "station_name"}
        )
        result = mapper.transform(features)
        assert "id" in result[0]
        assert "station_name" in result[0]
        assert "extra" in result[0]  # unmapped fields pass through

    def test_unmapped_fields_preserved(self):
        """Fields not in the mapping should remain unchanged."""
        features = [{"a": 1, "b": 2, "c": 3}]
        mapper = AttributeMapper(mapping={"a": "alpha"})
        result = mapper.transform(features)
        assert result[0] == {"alpha": 1, "b": 2, "c": 3}

    def test_empty_mapping(self):
        """Empty mapping should return features unchanged."""
        features = [{"a": 1, "b": 2}]
        mapper = AttributeMapper(mapping={})
        result = mapper.transform(features)
        assert result[0] == {"a": 1, "b": 2}


class TestStaffingClassifier:
    """Tests for the Staffing Classifier Transformer."""

    def test_assigns_staffing_levels(self):
        """Classify features into high/medium/low buckets."""
        features = [
            {"staff_count": 45},
            {"staff_count": 30},
            {"staff_count": 10},
            {"staff_count": None},
            {"staff_count": "40"},
            {"staff_count": "not a number"},
        ]
        classifier = StaffingClassifier()
        result = classifier.transform(features)
        assert [f["staffing_level"] for f in result] == [
            "high",
            "medium",
            "low",
            "low",
            "high",
            "low",
        ]

    def test_invalid_threshold_order_raises(self):
        """High threshold must be >= medium threshold."""
        with pytest.raises(ValueError):
            StaffingClassifier(high_threshold=20, medium_threshold=30)
