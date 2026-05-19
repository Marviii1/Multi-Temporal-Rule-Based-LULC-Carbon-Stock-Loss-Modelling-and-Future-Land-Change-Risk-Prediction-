"""Criteria standardisation helpers."""

from __future__ import annotations

import numpy as np


def min_max_standardize(values, benefit: bool = True):
    """Standardise values to [0, 1], reversing cost criteria when requested."""
    arr = np.asarray(values, dtype=float)
    min_val = np.nanmin(arr)
    max_val = np.nanmax(arr)
    if np.isclose(max_val, min_val):
        scaled = np.zeros_like(arr, dtype=float)
    else:
        scaled = (arr - min_val) / (max_val - min_val)
    return scaled if benefit else 1 - scaled
