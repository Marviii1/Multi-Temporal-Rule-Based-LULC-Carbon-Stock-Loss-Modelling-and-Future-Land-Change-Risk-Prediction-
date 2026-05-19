"""Vector IO and CRS validation helpers."""

from __future__ import annotations

from pathlib import Path


def _geopandas():
    try:
        import geopandas as gpd
    except ImportError as exc:
        raise ImportError("geopandas is required for vector IO. Activate gis_env before running.") from exc
    return gpd


def load_vector(path: str | Path):
    """Load a vector dataset with geopandas."""
    gpd = _geopandas()
    vector_path = Path(path)
    if not vector_path.exists():
        raise FileNotFoundError(f"Vector file not found: {vector_path.resolve()}")
    return gpd.read_file(vector_path)


def ensure_crs(gdf, target_crs: str):
    """Return a GeoDataFrame in the requested CRS."""
    if gdf.crs is None:
        raise ValueError("Input vector has no CRS. Define CRS before processing.")
    if str(gdf.crs) != target_crs:
        return gdf.to_crs(target_crs)
    return gdf
