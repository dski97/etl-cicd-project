"""
csv_reader.py — CSV Reader
============================
FME Equivalent: CSV Reader
Reads a CSV file and returns a list of feature dictionaries.

In FME, a Reader is a component that ingests data from a specific
format. Each row becomes a "feature" that flows through the pipeline.
Here, each row becomes a Python dict.
"""

import csv
from pathlib import Path


class CSVReader:
    """Read features from a CSV file."""

    def __init__(self, filepath: str, encoding: str = "utf-8"):
        self.filepath = Path(filepath)
        self.encoding = encoding

    def read(self) -> list[dict]:
        """
        Read all rows from the CSV and return as a list of dicts.

        Each dict represents one feature (one row), with keys
        being the column headers.
        """
        if not self.filepath.exists():
            raise FileNotFoundError(
                f"CSV file not found: {self.filepath}"
            )

        features = []
        with open(self.filepath, "r", encoding=self.encoding) as f:
            reader = csv.DictReader(f)
            for row in reader:
                features.append(dict(row))

        return features
