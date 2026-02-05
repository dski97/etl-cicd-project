"""
geojson_writer.py — GeoJSON Writer
=====================================
FME Equivalent: GeoJSON Writer

Takes a list of feature dicts and writes them as a
GeoJSON FeatureCollection. Builds Point geometry from
longitude/latitude fields.
"""

import json
from pathlib import Path


class GeoJSONWriter:
    """Write features to a GeoJSON file."""

    def __init__(
        self,
        filepath: str,
        longitude_field: str = "longitude",
        latitude_field: str = "latitude",
    ):
        self.filepath = Path(filepath)
        self.longitude_field = longitude_field
        self.latitude_field = latitude_field

    def write(self, features: list[dict]) -> None:
        """Write features as a GeoJSON FeatureCollection."""
        # Ensure output directory exists
        self.filepath.parent.mkdir(parents=True, exist_ok=True)

        geojson_features = []
        for feature in features:
            # Build geometry from coordinate fields
            lon = feature.get(self.longitude_field)
            lat = feature.get(self.latitude_field)

            # Use existing _geometry if present, otherwise build Point
            if "_geometry" in feature:
                geometry = feature.pop("_geometry")
            elif lon is not None and lat is not None:
                geometry = {
                    "type": "Point",
                    "coordinates": [float(lon), float(lat)],
                }
            else:
                geometry = None

            # Remove coordinate fields from properties
            # (they're now in the geometry)
            properties = {
                k: v
                for k, v in feature.items()
                if k not in (self.longitude_field, self.latitude_field)
            }

            geojson_features.append(
                {
                    "type": "Feature",
                    "geometry": geometry,
                    "properties": properties,
                }
            )

        feature_collection = {
            "type": "FeatureCollection",
            "features": geojson_features,
        }

        with open(self.filepath, "w") as f:
            json.dump(feature_collection, f, indent=2)
