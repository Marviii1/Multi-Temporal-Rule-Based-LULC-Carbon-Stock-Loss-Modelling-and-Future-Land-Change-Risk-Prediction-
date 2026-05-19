"""Configuration loading helpers."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml


def project_root() -> Path:
    """Return the repository root based on this file location."""
    return Path(__file__).resolve().parents[1]


def resolve_path(path: str | Path, base: Path | None = None) -> Path:
    """Resolve a possibly relative path against the project root or supplied base."""
    candidate = Path(path)
    if candidate.is_absolute():
        return candidate
    return (base or project_root()) / candidate


def load_yaml(path: str | Path) -> dict[str, Any]:
    """Load a YAML file and return a dictionary."""
    yaml_path = resolve_path(path)
    if not yaml_path.exists():
        raise FileNotFoundError(f"Configuration file not found: {yaml_path}")
    with yaml_path.open("r", encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}
    if not isinstance(data, dict):
        raise ValueError(f"Expected YAML mapping in {yaml_path}")
    return data


def load_project_config(path: str | Path = "config/project_config.yml") -> dict[str, Any]:
    """Load the main project configuration."""
    config = load_yaml(path)
    config["_config_path"] = str(resolve_path(path))
    config["_project_root"] = str(project_root())
    return config


def require_path(path: str | Path, description: str = "Required input") -> Path:
    """Return a resolved path or raise a clear missing-input error."""
    resolved = resolve_path(path)
    if not resolved.exists():
        raise FileNotFoundError(f"{description} is missing. Expected: {resolved}")
    return resolved
