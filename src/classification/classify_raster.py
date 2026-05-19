"""Raster classification skeletons."""

from __future__ import annotations

from pathlib import Path

import numpy as np

from src.utils.raster_utils import read_raster, write_raster


def classify_feature_stack(feature_stack_path: str | Path, model, output_path: str | Path) -> Path:
    """Classify a multi-band feature stack with a fitted sklearn-like model."""
    import rasterio

    with rasterio.open(feature_stack_path) as src:
        stack = src.read()
        profile = src.profile.copy()
    bands, height, width = stack.shape
    X = stack.reshape(bands, height * width).T
    valid = np.all(np.isfinite(X), axis=1)
    predicted = np.zeros(height * width, dtype=np.uint8)
    if valid.any():
        predicted[valid] = model.predict(X[valid]).astype(np.uint8)
    return write_raster(output_path, predicted.reshape(height, width), profile, nodata=0)


def read_classified_raster(path: str | Path):
    """Read a classified raster."""
    return read_raster(path, band=1, masked=False)
