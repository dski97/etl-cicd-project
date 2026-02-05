"""
attribute_mapper.py — Attribute Mapper Transformer
====================================================
FME Equivalent: AttributeRenamer / AttributeCreator

Renames feature attributes based on a mapping dictionary.
Unmapped attributes are passed through unchanged.

In FME, the AttributeRenamer lets you rename, copy, or
remove attributes. This implementation handles renaming.
"""


class AttributeMapper:
    """Rename feature attributes based on a mapping."""

    def __init__(self, mapping: dict[str, str]):
        """
        Args:
            mapping: Dict of {old_name: new_name} pairs.
                     Attributes not in the mapping pass through unchanged.
        """
        self.mapping = mapping

    def transform(self, features: list[dict]) -> list[dict]:
        """Apply attribute renaming to all features."""
        result = []
        for feature in features:
            new_feature = {}
            for key, value in feature.items():
                new_key = self.mapping.get(key, key)
                new_feature[new_key] = value
            result.append(new_feature)
        return result
