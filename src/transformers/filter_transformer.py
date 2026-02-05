"""
filter_transformer.py — Filter Transformer
=============================================
FME Equivalent: Tester / TestFilter

Filters features based on attribute values.
Supports operators: equals, not_equals, in, not_in,
greater_than, less_than, contains.

In FME, the Tester transformer routes features to
PASSED or FAILED ports. Here we simply keep features
that pass (equivalent to connecting only the PASSED port).
"""


class FilterTransformer:
    """Filter features by attribute value."""

    OPERATORS = {
        "equals": lambda val, target: val == target,
        "not_equals": lambda val, target: val != target,
        "in": lambda val, target: val in target,
        "not_in": lambda val, target: val not in target,
        "greater_than": lambda val, target: float(val) > float(target),
        "less_than": lambda val, target: float(val) < float(target),
        "contains": lambda val, target: str(target) in str(val),
    }

    def __init__(self, field: str, operator: str, value):
        if operator not in self.OPERATORS:
            raise ValueError(
                f"Unknown operator '{operator}'. "
                f"Supported: {list(self.OPERATORS.keys())}"
            )
        self.field = field
        self.operator = operator
        self.value = value

    def transform(self, features: list[dict]) -> list[dict]:
        """Return only features that pass the filter condition."""
        op_func = self.OPERATORS[self.operator]
        return [
            f for f in features
            if self.field in f and op_func(f[self.field], self.value)
        ]
