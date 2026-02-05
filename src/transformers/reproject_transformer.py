"""
reproject_transformer.py — Coordinate Reprojection Transformer
================================================================
FME Equivalent: Reprojector / CoordinateSystemSetter

🏋️ EXERCISE: Implement this transformer!

This transformer should convert coordinates from one CRS to another.

Hints:
  - Use pyproj (already in requirements.txt)
  - Create a pyproj.Transformer in __init__
  - In transform(), update the lat/lon fields on each feature
  - Think about what fields hold the coordinates (they may have
    been renamed by a previous AttributeMapper!)

Example usage in pipeline_config.yml:
  - type: reproject
    params:
      source_crs: "EPSG:4326"
      target_crs: "EPSG:3857"
      lon_field: "lon"
      lat_field: "lat"
"""


class ReprojectTransformer:
    """Reproject feature coordinates between CRS."""

    def __init__(
        self,
        source_crs: str = "EPSG:4326",
        target_crs: str = "EPSG:3857",
        lon_field: str = "lon",
        lat_field: str = "lat",
    ):
        self.source_crs = source_crs
        self.target_crs = target_crs
        self.lon_field = lon_field
        self.lat_field = lat_field

    def transform(self, features: list[dict]) -> list[dict]:
        """
        Reproject coordinates on each feature.

        TODO: Implement this method!
        Steps:
          1. from pyproj import Transformer
          2. transformer = Transformer.from_crs(
                 self.source_crs, self.target_crs, always_xy=True
             )
          3. For each feature, transform the lon/lat values
          4. Return the updated features
        """
        raise NotImplementedError(
            "ReprojectTransformer is not yet implemented. "
            "This is an exercise — see the docstring for hints!"
        )
