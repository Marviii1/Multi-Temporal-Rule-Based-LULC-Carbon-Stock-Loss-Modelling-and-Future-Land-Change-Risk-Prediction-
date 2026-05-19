"""Raster IO utilities with graceful dependency handling."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import numpy as np


def _rasterio():
    try:
        import rasterio
    except ImportError as exc:
        raise ImportError("rasterio is required for raster IO. Activate gis_env before running.") from exc
    return rasterio


def read_raster(path: str | Path, band: int = 1, masked: bool = True) -> tuple[np.ndarray, dict[str, Any]]:
    """Read a single raster band and return array plus profile."""
    rasterio = _rasterio()
    with rasterio.open(path) as src:
        arr = src.read(band, masked=masked)
        profile = src.profile.copy()
    return np.asarray(arr), profile


def write_raster(path: str | Path, array: np.ndarray, profile: dict[str, Any], nodata: float | int | None = None) -> Path:
    """Write a single-band GeoTIFF using a source raster profile."""
    rasterio = _rasterio()
    output = Path(path)
    output.parent.mkdir(parents=True, exist_ok=True)
    out_profile = profile.copy()
    out_profile.update(count=1, dtype=str(array.dtype), driver="GTiff")
    if nodata is not None:
        out_profile["nodata"] = nodata
    with rasterio.open(output, "w", **out_profile) as dst:
        dst.write(array, 1)
    return output


def pixel_area_hectares(profile: dict[str, Any]) -> float:
    """Estimate pixel area in hectares from affine transform units."""
    transform = profile.get("transform")
    if transform is None:
        raise ValueError("Raster profile is missing transform.")
    return abs(transform.a * transform.e) / 10000.0
