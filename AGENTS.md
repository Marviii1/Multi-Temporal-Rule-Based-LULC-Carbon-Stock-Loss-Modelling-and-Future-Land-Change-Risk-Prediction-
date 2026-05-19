# Repository Instructions for Codex Agents

This repository is a reproducible geospatial Python project for land-cover transition, carbon accounting, future land-change risk prediction, and REDD+/sustainable land-use decision support.

## Non-Negotiable Environment Rules

- Do not create a new Python environment.
- Do not install packages unless the user explicitly asks.
- Use the user's existing `gis_env` environment.
- Do not run `conda`, `mamba`, `pip install`, `uv`, `poetry install`, or virtual environment creation commands unless explicitly requested.
- `requirements.txt` and `environment.yml` are documentation/reproducibility files only.

## Workflow Rules

- Keep the workflow CLI-first and reproducible.
- Avoid hard-coded absolute paths.
- Use YAML configuration files in `config/` for study area, data paths, class schema, carbon coefficients, model settings, and scenarios.
- Do not include heat, LST, thermal stress, urban heat island, or thermal vulnerability modules.
- Do not download real data unless explicitly asked.
- Do not execute the full geospatial workflow unless explicitly asked.
- Do not delete or overwrite user files without permission.
- If a file already exists, inspect it first and update carefully.

## Coding Style

- Prefer modular functions with clear docstrings.
- Keep Windows compatibility in mind when handling paths.
- Use `pathlib.Path` for filesystem paths.
- Use graceful optional imports for heavy GIS/statistical dependencies.
- Fail clearly when expected inputs are missing, including the expected path.
- Keep scripts safe for later manual execution.

## Data and Output Policy

- Raw data belongs in `data/raw/`.
- Derived but intermediate files belong in `data/interim/`.
- Analysis-ready products belong in `data/processed/`.
- Presentation-ready maps, tables, reports, and dashboard exports belong in `outputs/`.
- Do not fabricate results. Placeholder files should be clearly labelled as scaffolding.
