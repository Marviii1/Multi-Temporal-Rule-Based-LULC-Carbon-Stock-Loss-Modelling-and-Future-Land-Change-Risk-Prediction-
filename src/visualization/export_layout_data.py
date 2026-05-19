"""Export helpers for ArcGIS Pro/QGIS layout production."""

from __future__ import annotations

from pathlib import Path


def layout_export_manifest(outputs_dir: str | Path) -> list[Path]:
    """List files that can be used in external cartographic layouts."""
    path = Path(outputs_dir)
    if not path.exists():
        return []
    patterns = ["*.tif", "*.gpkg", "*.geojson", "*.csv", "*.png", "*.pdf"]
    files: list[Path] = []
    for pattern in patterns:
        files.extend(path.rglob(pattern))
    return sorted(files)
