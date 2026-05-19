"""Carbon coefficient loading and lookup."""

from __future__ import annotations

from src.config import load_yaml


def load_carbon_coefficients(path: str = "config/carbon_coefficients.yml") -> dict:
    """Load carbon coefficient YAML."""
    return load_yaml(path)


def class_density_lookup(lulc_schema: dict, coefficients: dict) -> dict[int, float]:
    """Map LULC class ids to carbon densities."""
    densities = coefficients.get("carbon_density", {})
    lookup = {}
    for item in lulc_schema.get("classes", []):
        key = item["carbon_coefficient_key"]
        lookup[int(item["id"])] = float(densities.get(key, 0.0))
    return lookup
