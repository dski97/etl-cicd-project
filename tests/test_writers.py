"""
test_writers.py — Tests for Writer components
================================================
These tests validate that writers produce correct output.
"""

import json
import csv

from src.writers.geojson_writer import GeoJSONWriter
from src.writers.csv_writer import CSVWriter


class TestGeoJSONWriter:
    """Tests for the GeoJSON Writer."""

    def test_writes_valid_geojson(self, tmp_path):
        """Verify output is valid GeoJSON FeatureCollection."""
        output_file = tmp_path / "output.geojson"
        features = [
            {"id": "1", "name": "Station A", "lon": "-72.68", "lat": "41.76"}
        ]
        writer = GeoJSONWriter(
            filepath=str(output_file),
            longitude_field="lon",
            latitude_field="lat",
        )
        writer.write(features)

        with open(output_file) as f:
            result = json.load(f)

        assert result["type"] == "FeatureCollection"
        assert len(result["features"]) == 1
        assert result["features"][0]["geometry"]["type"] == "Point"

    def test_creates_output_directory(self, tmp_path):
        """Verify writer creates parent directories if needed."""
        output_file = tmp_path / "nested" / "dir" / "output.geojson"
        writer = GeoJSONWriter(filepath=str(output_file))
        writer.write([{"name": "test", "lon": "0", "lat": "0"}])
        assert output_file.exists()


class TestCSVWriter:
    """Tests for the CSV Writer."""

    def test_writes_csv_with_headers(self, tmp_path):
        """Verify CSV output has correct headers and data."""
        output_file = tmp_path / "output.csv"
        features = [
            {"id": "1", "name": "Station A"},
            {"id": "2", "name": "Station B"},
        ]
        writer = CSVWriter(filepath=str(output_file))
        writer.write(features)

        with open(output_file) as f:
            reader = csv.DictReader(f)
            rows = list(reader)

        assert len(rows) == 2
        assert rows[0]["name"] == "Station A"

    def test_empty_features_no_file(self, tmp_path):
        """Verify writer handles empty feature list gracefully."""
        output_file = tmp_path / "empty.csv"
        writer = CSVWriter(filepath=str(output_file))
        writer.write([])
        assert not output_file.exists()
