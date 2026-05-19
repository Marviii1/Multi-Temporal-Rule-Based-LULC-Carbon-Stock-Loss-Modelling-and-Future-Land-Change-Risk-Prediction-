"""Population driver helpers."""

from __future__ import annotations


def prepare_population_density_message(population_path: str, output_path: str) -> str:
    """Describe population density preparation."""
    return f"Clip/reproject population density raster from {population_path} to {output_path}."
