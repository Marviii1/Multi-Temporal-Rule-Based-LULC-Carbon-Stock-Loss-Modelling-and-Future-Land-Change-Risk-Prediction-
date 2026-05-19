"""Safe Google Earth Engine export placeholders."""

from __future__ import annotations


def describe_expected_exports(config: dict) -> list[str]:
    """Return descriptive export tasks without contacting GEE."""
    years = config.get("epochs", {}).get("selected_years", [])
    boundary = config.get("study_area", {}).get("boundary_path", "data/raw/boundaries/study_area.gpkg")
    return [f"Prepare imagery export for {year} clipped to {boundary}" for year in years]
