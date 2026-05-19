"""Change map helpers."""

from __future__ import annotations

import numpy as np


def compare_classes(epoch_a: np.ndarray, epoch_b: np.ndarray, nodata: int = 0) -> np.ndarray:
    """Return 1 where class changed, 0 where persistent, and nodata for invalid pixels."""
    if epoch_a.shape != epoch_b.shape:
        raise ValueError("Classified rasters must have the same shape.")
    out = np.where(epoch_a == epoch_b, 0, 1).astype(np.uint8)
    out[(epoch_a == nodata) | (epoch_b == nodata)] = nodata
    return out
