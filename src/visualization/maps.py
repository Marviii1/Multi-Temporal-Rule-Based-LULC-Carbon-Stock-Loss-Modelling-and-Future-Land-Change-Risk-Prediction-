"""Map export placeholders."""

from __future__ import annotations

from pathlib import Path


def export_map_placeholder(layer_path: str | Path, output_path: str | Path) -> dict:
    """Return metadata for a future map export."""
    return {"layer": str(layer_path), "output": str(output_path), "status": "pending"}
