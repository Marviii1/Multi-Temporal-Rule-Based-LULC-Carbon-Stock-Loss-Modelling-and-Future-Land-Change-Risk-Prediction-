"""Shared CLI helpers for safe project scripts."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.config import load_project_config, load_yaml, resolve_path
from src.logging_utils import setup_logging


def parse_config_arg(description: str):
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("--config", default="config/project_config.yml", help="Path to project_config.yml")
    args = parser.parse_args()
    config = load_project_config(args.config)
    logger = setup_logging(config, name=Path(__file__).stem)
    return config, logger


def require_or_skip(path: str | Path, logger, label: str) -> bool:
    resolved = resolve_path(path)
    if not resolved.exists():
        logger.warning("%s is missing. Expected: %s", label, resolved)
        logger.info("Skipping heavy processing until the required input is provided.")
        return False
    return True


def load_related_config(config: dict, key_path: tuple[str, ...], default_path: str) -> dict:
    """Load a YAML file referenced from project_config.yml."""
    current = config
    for key in key_path:
        current = current.get(key, {}) if isinstance(current, dict) else {}
    return load_yaml(current or default_path)


def expected_path(pattern: str, year: int, base_dir: str | Path) -> Path:
    """Resolve a year-formatted file pattern under a configured directory."""
    return resolve_path(Path(base_dir) / pattern.format(year=year))
