"""Terrain driver layer helpers."""

from __future__ import annotations

import numpy as np


def slope_from_dem(dem: np.ndarray, pixel_size: float) -> np.ndarray:
    """Calculate approximate slope in degrees from a DEM array."""
    gy, gx = np.gradient(dem.astype(float), pixel_size)
    return np.degrees(np.arctan(np.sqrt(gx**2 + gy**2)))


def prepare_elevation_message(dem_path: str, output_path: str) -> str:
    """Describe DEM preparation."""
    return f"Clip/reproject DEM from {dem_path} to {output_path}."
