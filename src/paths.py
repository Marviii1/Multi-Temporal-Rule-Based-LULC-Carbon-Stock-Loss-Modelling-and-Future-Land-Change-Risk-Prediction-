"""Project path creation utilities."""

from __future__ import annotations

import argparse
from pathlib import Path

from src.config import load_project_config, resolve_path


DEFAULT_DIRECTORIES = [
    "data/raw",
    "data/interim",
    "data/processed",
    "outputs/maps",
    "outputs/figures",
    "outputs/tables",
    "outputs/carbon_accounts",
    "outputs/reports/logs",
    "outputs/dashboards",
    "models/lulc_classifier",
    "models/deforestation_model",
    "models/urban_growth_model",
]


def ensure_directories(config: dict | None = None) -> list[Path]:
    """Create expected output and working directories."""
    directories = list(DEFAULT_DIRECTORIES)
    if config:
        for value in (config.get("paths") or {}).values():
            if isinstance(value, str):
                directories.append(value)
    created = []
    for directory in directories:
        path = resolve_path(directory)
        path.mkdir(parents=True, exist_ok=True)
        created.append(path)
    return created


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="config/project_config.yml")
    args = parser.parse_args()
    config = load_project_config(args.config)
    for path in ensure_directories(config):
        print(path)


if __name__ == "__main__":
    main()
