"""Weighted overlay helpers."""

from __future__ import annotations

import numpy as np


def weighted_overlay(criteria: dict[str, np.ndarray], weights: dict[str, float]) -> np.ndarray:
    """Combine standardised criteria using normalised weights."""
    if not criteria:
        raise ValueError("At least one criterion is required.")
    total_weight = sum(float(weights.get(name, 0)) for name in criteria)
    if total_weight <= 0:
        raise ValueError("Weights must sum to a positive value.")
    output = None
    for name, arr in criteria.items():
        weighted = np.asarray(arr, dtype=float) * (float(weights.get(name, 0)) / total_weight)
        output = weighted if output is None else output + weighted
    return output
