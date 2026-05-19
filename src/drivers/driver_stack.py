"""Driver stack helpers."""

from __future__ import annotations

from pathlib import Path


def list_available_driver_layers(driver_dir: str | Path) -> list[Path]:
    """List driver raster layers in a directory."""
    path = Path(driver_dir)
    if not path.exists():
        return []
    return sorted(list(path.glob("*.tif")) + list(path.glob("*.tiff")))


def prepare_driver_stack(layer_paths: list[str | Path], output_path: str | Path) -> dict:
    """Return metadata for a future stacked raster build."""
    return {"layers": [str(Path(p)) for p in layer_paths], "output_path": str(output_path), "status": "pending"}
