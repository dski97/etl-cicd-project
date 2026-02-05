"""
csv_writer.py — CSV Writer
=============================
FME Equivalent: CSV Writer

Takes a list of feature dicts and writes them to a CSV file.
Automatically determines column headers from the feature keys.
"""

import csv
from pathlib import Path


class CSVWriter:
    """Write features to a CSV file."""

    def __init__(self, filepath: str, encoding: str = "utf-8"):
        self.filepath = Path(filepath)
        self.encoding = encoding

    def write(self, features: list[dict]) -> None:
        """Write features as CSV rows."""
        if not features:
            return

        self.filepath.parent.mkdir(parents=True, exist_ok=True)

        # Collect all unique keys across features for headers
        headers = []
        seen = set()
        for feature in features:
            for key in feature.keys():
                if key not in seen and key != "_geometry":
                    headers.append(key)
                    seen.add(key)

        with open(self.filepath, "w", encoding=self.encoding, newline="") as f:
            writer = csv.DictWriter(
                f, fieldnames=headers, extrasaction="ignore"
            )
            writer.writeheader()
            writer.writerows(features)
