"""
pipeline.py — Pipeline Orchestrator
=====================================
This is the equivalent of FME Desktop's execution engine.
It reads a pipeline config (the "workbench") and executes
each step: reader → transformers → writer.

FME Concept Mapping:
  - This file      = FME Engine
  - Config YAML    = FME Workbench (.fmw)
  - Features (list of dicts) = FME Feature objects flowing through
"""

import sys
from pathlib import Path

# Add project root to path — must happen before src imports
PROJECT_ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

import yaml  # noqa: E402
from src.readers.csv_reader import CSVReader
from src.readers.geojson_reader import GeoJSONReader
from src.readers.api_reader import APIReader
from src.transformers.filter_transformer import FilterTransformer
from src.transformers.attribute_mapper import AttributeMapper
from src.transformers.reproject_transformer import ReprojectTransformer
from src.transformers.staffing_classifier import StaffingClassifier
from src.writers.geojson_writer import GeoJSONWriter
from src.writers.csv_writer import CSVWriter


# ── Registry ─────────────────────────────────────────────
# Maps config type strings to Python classes.
# When you add a new reader/transformer/writer, register it here.

READERS = {
    "csv": CSVReader,
    "geojson": GeoJSONReader,
    "api": APIReader,
}

TRANSFORMERS = {
    "filter": FilterTransformer,
    "attribute_mapper": AttributeMapper,
    "reproject": ReprojectTransformer,
    "staffing_classifier": StaffingClassifier,
}

WRITERS = {
    "geojson": GeoJSONWriter,
    "csv": CSVWriter,
}


def load_config(config_path: str) -> dict:
    """Load and return the pipeline configuration YAML."""
    with open(config_path, "r") as f:
        return yaml.safe_load(f)


def run_pipeline(config_path: str = "pipeline_config.yml") -> list[dict]:
    """
    Execute the full ETL pipeline defined in the config.

    This mirrors how FME processes a workbench:
    1. Read features from source
    2. Pass features through each transformer in order
    3. Write features to destination

    Returns the final list of features (for testing purposes).
    """
    config = load_config(config_path)
    pipeline_def = config["pipeline"]

    print(f"\n{'='*60}")
    print(f"  Pipeline: {pipeline_def['name']}")
    print(f"  {pipeline_def.get('description', '')}")
    print(f"{'='*60}\n")

    # ── Step 1: READ ──────────────────────────────────────
    reader_conf = pipeline_def["reader"]
    reader_type = reader_conf["type"]
    reader_params = reader_conf.get("params", {})

    if reader_type not in READERS:
        raise ValueError(f"Unknown reader type: {reader_type}")

    reader = READERS[reader_type](**reader_params)
    features = reader.read()
    print(f"[READER:{reader_type}] Read {len(features)} features")

    # ── Step 2: TRANSFORM ─────────────────────────────────
    for i, tx_conf in enumerate(pipeline_def.get("transformers", [])):
        tx_type = tx_conf["type"]
        tx_params = tx_conf.get("params", {})

        if tx_type not in TRANSFORMERS:
            raise ValueError(f"Unknown transformer type: {tx_type}")

        transformer = TRANSFORMERS[tx_type](**tx_params)
        before_count = len(features)
        features = transformer.transform(features)
        print(
            f"[TRANSFORMER:{tx_type}] "
            f"{before_count} → {len(features)} features"
        )

    # ── Step 3: WRITE ─────────────────────────────────────
    writer_conf = pipeline_def["writer"]
    writer_type = writer_conf["type"]
    writer_params = writer_conf.get("params", {})

    if writer_type not in WRITERS:
        raise ValueError(f"Unknown writer type: {writer_type}")

    writer = WRITERS[writer_type](**writer_params)
    writer.write(features)
    print(f"[WRITER:{writer_type}] Wrote {len(features)} features")

    print(f"\n{'='*60}")
    print("  Pipeline complete!")
    print(f"{'='*60}\n")

    return features


if __name__ == "__main__":
    config_file = sys.argv[1] if len(sys.argv) > 1 else "pipeline_config.yml"
    run_pipeline(config_file)
