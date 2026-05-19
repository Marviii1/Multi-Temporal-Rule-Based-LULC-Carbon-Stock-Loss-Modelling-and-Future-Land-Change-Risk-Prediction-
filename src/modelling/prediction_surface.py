"""Prediction surface export skeleton."""

from __future__ import annotations

from pathlib import Path


def export_probability_surface_placeholder(output_path: str | Path) -> dict:
    """Return metadata for a future probability raster export."""
    return {"output_path": str(output_path), "status": "pending", "description": "Probability surface export requires a fitted model and aligned driver stack."}
