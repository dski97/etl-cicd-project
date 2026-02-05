"""
api_reader.py — REST API Reader
==================================
FME Equivalent: HTTP Caller (as a Reader)

🏋️ EXERCISE: Implement this reader!

This reader should:
1. Make a GET request to a URL
2. Parse the JSON response
3. If it's GeoJSON, extract features like GeoJSONReader does
4. If it's plain JSON (list of objects), return as-is

Suggested test API (no auth required):
  USGS Earthquakes (past day):
  https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_day.geojson

Hints:
  - Use the `requests` library (already in requirements.txt)
  - Handle HTTP errors gracefully
  - Consider adding a timeout parameter
  - Think about how FME's HTTPCaller handles pagination...
    (that's a bonus challenge)
"""


class APIReader:
    """Read features from a REST API endpoint."""

    def __init__(self, url: str, timeout: int = 30, **kwargs):
        self.url = url
        self.timeout = timeout

    def read(self) -> list[dict]:
        """
        Fetch data from the API and return as a list of dicts.

        TODO: Implement this method!
        Steps:
          1. import requests
          2. response = requests.get(self.url, timeout=self.timeout)
          3. response.raise_for_status()
          4. Parse the JSON — check if it's GeoJSON or plain JSON
          5. Return list of feature dicts
        """
        raise NotImplementedError(
            "APIReader is not yet implemented. "
            "This is an exercise — see the docstring for hints!"
        )
