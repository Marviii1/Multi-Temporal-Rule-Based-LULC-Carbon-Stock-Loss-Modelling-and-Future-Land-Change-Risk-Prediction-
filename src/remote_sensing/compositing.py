"""Composite raster helpers."""

from __future__ import annotations

import numpy as np


def median_composite(arrays: list[np.ndarray]) -> np.ndarray:
    """Return a median composite from aligned arrays."""
    if not arrays:
        raise ValueError("No arrays supplied for compositing.")
    return np.nanmedian(np.stack(arrays), axis=0)
