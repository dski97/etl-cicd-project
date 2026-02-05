"""
geojson_reader.py — GeoJSON Reader
=====================================
FME Equivalent: GeoJSON Reader
Reads a GeoJSON file and returns features as a list of dicts.

Each GeoJSON Feature's properties become the dict keys,
with geometry stored under a '_geometry' key.
"""

import json
from pathlib import Path


class GeoJSONReader:
    """Read features from a GeoJSON file."""

    def __init__(self, filepath: str, encoding: str = "utf-8"):
        self.filepath = Path(filepath)
        self.encoding = encoding

    def read(self) -> list[dict]:
        """Read GeoJSON and return features as flat dicts."""
        if not self.filepath.exists():
            raise FileNotFoundError(
                f"GeoJSON file not found: {self.filepath}"
            )

        with open(self.filepath, "r", encoding=self.encoding) as f:
            geojson = json.load(f)

        features = []
        for feature in geojson.get("features", []):
            record = dict(feature.get("properties", {}))
            record["_geometry"] = feature.get("geometry")
            features.append(record)

        return features
