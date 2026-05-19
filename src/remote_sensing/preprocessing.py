"""Raster preprocessing helpers."""

from __future__ import annotations

from pathlib import Path


def check_raster_crs(path: str | Path) -> str:
    """Return the CRS string for a raster."""
    import rasterio

    with rasterio.open(path) as src:
        if src.crs is None:
            raise ValueError(f"Raster has no CRS: {path}")
        return src.crs.to_string()


def clip_raster_to_vector(raster_path: str | Path, vector_path: str | Path, output_path: str | Path) -> Path:
    """Clip a raster to a vector boundary."""
    import geopandas as gpd
    import rasterio
    from rasterio.mask import mask

    geoms = gpd.read_file(vector_path)
    with rasterio.open(raster_path) as src:
        if geoms.crs != src.crs:
            geoms = geoms.to_crs(src.crs)
        clipped, transform = mask(src, geoms.geometry, crop=True)
        profile = src.profile.copy()
        profile.update(height=clipped.shape[1], width=clipped.shape[2], transform=transform)
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    with rasterio.open(output, "w", **profile) as dst:
        dst.write(clipped)
    return output
