"""
test_readers.py — Tests for Reader components
================================================
These tests validate that readers correctly ingest data.

In CI/CD, these run automatically on every push to catch
regressions before they reach production.
"""

import pytest
import json

from src.readers.csv_reader import CSVReader
from src.readers.geojson_reader import GeoJSONReader


class TestCSVReader:
    """Tests for the CSV Reader."""

    def test_reads_all_rows(self, tmp_path):
        """Verify CSV reader returns correct number of features."""
        csv_file = tmp_path / "test.csv"
        csv_file.write_text(
            "id,name,lat,lon\n"
            "1,Station A,41.76,-72.68\n"
            "2,Station B,41.59,-72.87\n"
        )
        reader = CSVReader(filepath=str(csv_file))
        features = reader.read()
        assert len(features) == 2

    def test_preserves_field_names(self, tmp_path):
        """Verify CSV reader preserves column headers as dict keys."""
        csv_file = tmp_path / "test.csv"
        csv_file.write_text("station_id,name\n1,HQ\n")
        reader = CSVReader(filepath=str(csv_file))
        features = reader.read()
        assert "station_id" in features[0]
        assert "name" in features[0]

    def test_file_not_found_raises(self):
        """Verify CSV reader raises error for missing files."""
        reader = CSVReader(filepath="nonexistent.csv")
        with pytest.raises(FileNotFoundError):
            reader.read()

    def test_empty_csv_returns_empty_list(self, tmp_path):
        """Verify CSV reader handles empty files (headers only)."""
        csv_file = tmp_path / "empty.csv"
        csv_file.write_text("id,name\n")
        reader = CSVReader(filepath=str(csv_file))
        features = reader.read()
        assert features == []


class TestGeoJSONReader:
    """Tests for the GeoJSON Reader."""

    def test_reads_features(self, tmp_path):
        """Verify GeoJSON reader extracts features correctly."""
        geojson_file = tmp_path / "test.geojson"
        geojson_file.write_text(
            json.dumps(
                {
                    "type": "FeatureCollection",
                    "features": [
                        {
                            "type": "Feature",
                            "geometry": {
                                "type": "Point",
                                "coordinates": [-72.68, 41.76],
                            },
                            "properties": {"name": "Station A"},
                        }
                    ],
                }
            )
        )
        reader = GeoJSONReader(filepath=str(geojson_file))
        features = reader.read()
        assert len(features) == 1
        assert features[0]["name"] == "Station A"
        assert features[0]["_geometry"]["type"] == "Point"

    def test_file_not_found_raises(self):
        """Verify GeoJSON reader raises error for missing files."""
        reader = GeoJSONReader(filepath="nonexistent.geojson")
        with pytest.raises(FileNotFoundError):
            reader.read()
