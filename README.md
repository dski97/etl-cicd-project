# GIS ETL Pipeline — CI/CD & FME Concepts Learning Project

A hands-on project to teach **CI/CD pipelines** and **FME-style ETL thinking** using tools you already know (Python, GIS data, Git).

---

## 🎯 What You'll Learn

### CI/CD (GitHub Actions / GitLab CI)
- Writing workflow YAML files
- Automated linting (flake8/ruff), testing (pytest), and running pipelines on push
- Understanding triggers, jobs, steps, and artifacts
- Branch protection and merge gating

### FME Concepts (via Python)
- **Readers** → ingest data from various formats (CSV, GeoJSON, API)
- **Transformers** → reproject, filter, attribute mapping, spatial joins
- **Writers** → output to GeoJSON, CSV, or a database
- **Workbench thinking** → chaining readers → transformers → writers in a config-driven pipeline
- Understanding why FME exists and when it beats custom Python

---

## 📁 Project Structure

```
etl-cicd-project/
├── .github/
│   └── workflows/
│       └── ci.yml                 # ← GitHub Actions CI pipeline
├── .gitlab-ci.yml                 # ← GitLab CI equivalent (for comparison)
├── src/
│   ├── pipeline.py                # ← Main pipeline orchestrator
│   ├── readers/
│   │   ├── __init__.py
│   │   ├── csv_reader.py          # ← Read CSV files
│   │   ├── geojson_reader.py      # ← Read GeoJSON files
│   │   └── api_reader.py          # ← Read from a REST API
│   ├── transformers/
│   │   ├── __init__.py
│   │   ├── filter_transformer.py  # ← Filter features by attribute
│   │   ├── reproject_transformer.py # ← Coordinate reprojection
│   │   └── attribute_mapper.py    # ← Rename/remap fields
│   └── writers/
│       ├── __init__.py
│       ├── geojson_writer.py      # ← Write GeoJSON output
│       └── csv_writer.py          # ← Write CSV output
├── tests/
│   ├── test_readers.py
│   ├── test_transformers.py
│   └── test_writers.py
├── data/
│   ├── input/                     # ← Sample input data
│   │   └── fire_stations.csv
│   └── output/                    # ← Pipeline outputs (gitignored)
├── pipeline_config.yml            # ← FME-style declarative config
├── requirements.txt
├── .flake8
└── .gitignore
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- Git
- A GitHub account (free) OR GitLab account (free)

### Setup
```bash
# Clone your repo after pushing this project
git clone <your-repo-url>
cd etl-cicd-project

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Install dependencies
pip install -r requirements.txt

# Run the pipeline locally
python src/pipeline.py

# Run tests locally
pytest tests/ -v
```

---

## 📚 Learning Exercises (Do These In Order)

### Phase 1: Understand the FME-Style Architecture
1. **Read `pipeline_config.yml`** — this is like an FME Workbench definition. It declares what readers, transformers, and writers to use and in what order.
2. **Read `src/pipeline.py`** — this orchestrates everything based on the config, similar to how FME Desktop executes a workbench.
3. **Run the pipeline locally** (`python src/pipeline.py`) and inspect `data/output/`.
4. **Exercise:** Add a new transformer that calculates a buffer distance field (just a numeric attribute, no geometry needed yet). Wire it into the config.

### Phase 2: Get CI/CD Running
5. **Push this project to a new GitHub repo.**
6. **Go to the Actions tab** — you should see the CI workflow trigger automatically.
7. **Break something on purpose** (e.g., add a syntax error or fail a test) and push. Watch the pipeline fail. Fix it and push again.
8. **Exercise:** Add a new step to the CI pipeline that runs the actual ETL pipeline (`python src/pipeline.py`) after tests pass. Upload the output as a GitHub Actions artifact.

### Phase 3: Extend the Pipeline
9. **Add the API reader** — the skeleton is there. Implement it to pull from a public GeoJSON endpoint (e.g., USGS earthquake feed: `https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_day.geojson`).
10. **Add a spatial filter transformer** — filter features within a bounding box.
11. **Wire it all together** in a second pipeline config (`pipeline_config_earthquakes.yml`).
12. **Exercise:** Update CI to run BOTH pipeline configs.

### Phase 4: Level Up
13. **Add a matrix strategy** to the CI workflow — test on Python 3.10 and 3.12.
14. **Add a `deploy` job** that only runs on the `main` branch (learn about branch conditions).
15. **Try GitLab CI** — push the same repo to GitLab and use `.gitlab-ci.yml`. Compare the syntax and experience.
16. **Compare to FME:** Go through [FME Academy](https://community.safe.com/fme-academy) basics and note how each concept maps to what you built here.

---

## 🔗 FME Concept Mapping

| FME Concept        | This Project Equivalent          | Notes |
|--------------------|----------------------------------|-------|
| Workbench          | `pipeline_config.yml`            | Declarative definition of the ETL flow |
| Reader             | `src/readers/*.py`               | Ingest data from a source |
| Transformer        | `src/transformers/*.py`          | Modify, filter, reshape data |
| Writer             | `src/writers/*.py`               | Output data to a destination |
| Published Params   | Config YAML values               | Externalized parameters |
| Feature Type       | Python dicts (GeoJSON features)  | Individual records flowing through |
| FME Server/Flow    | GitHub Actions / GitLab CI       | Scheduled/triggered automation |

---

## 📖 Recommended Free Resources

### CI/CD
- [GitHub Actions Quickstart](https://docs.github.com/en/actions/quickstart)
- [GitLab CI/CD Tutorial](https://docs.gitlab.com/ee/ci/quick_start/)
- [CI/CD Concepts (GitLab docs)](https://docs.gitlab.com/ee/ci/introduction/)

### FME
- [FME Academy (free)](https://community.safe.com/fme-academy)
- [FME Basics Tutorial](https://docs.safe.com/fme/html/FME-Form-Documentation/FME-Form/Workbench/Workbench.htm)
