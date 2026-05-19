"""Deforestation rate helpers."""

from __future__ import annotations


def annual_deforestation_rate(initial_forest_area: float, final_forest_area: float, years: int) -> float:
    """Compute compound annual forest area change rate as a percentage."""
    if initial_forest_area <= 0 or years <= 0:
        raise ValueError("Initial forest area and years must be positive.")
    ratio = final_forest_area / initial_forest_area
    return (1 - ratio ** (1 / years)) * 100
