"""Training sample loading and raster sampling."""

from __future__ import annotations

from pathlib import Path

import numpy as np


def load_training_samples(path: str | Path, label_column: str = "class_id"):
    """Load vector training samples and validate the label column."""
    import geopandas as gpd

    samples = gpd.read_file(path)
    if label_column not in samples.columns:
        raise ValueError(f"Training samples must contain '{label_column}'.")
    if samples.geometry.is_empty.any():
        raise ValueError("Training samples contain empty geometries.")
    return samples


def extract_raster_values_at_points(raster_path: str | Path, points_gdf, band_names: list[str] | None = None):
    """Extract multi-band raster values at point geometries."""
    import rasterio

    with rasterio.open(raster_path) as src:
        points = points_gdf.to_crs(src.crs) if points_gdf.crs != src.crs else points_gdf
        coords = [(geom.x, geom.y) for geom in points.geometry]
        values = np.array([sample for sample in src.sample(coords)])
    columns = band_names or [f"band_{i+1}" for i in range(values.shape[1])]
    return values, columns
