"""Transition matrix calculations."""

from __future__ import annotations

import numpy as np
import pandas as pd


def transition_codes(epoch_a: np.ndarray, epoch_b: np.ndarray, multiplier: int = 100) -> np.ndarray:
    """Encode transitions as from_class * multiplier + to_class."""
    if epoch_a.shape != epoch_b.shape:
        raise ValueError("Classified rasters must have the same shape.")
    return epoch_a.astype(np.int32) * multiplier + epoch_b.astype(np.int32)


def transition_matrix(epoch_a: np.ndarray, epoch_b: np.ndarray, class_ids: list[int], nodata: int = 0) -> pd.DataFrame:
    """Return a class-by-class transition count matrix."""
    if epoch_a.shape != epoch_b.shape:
        raise ValueError("Classified rasters must have the same shape.")
    rows = []
    valid = (epoch_a != nodata) & (epoch_b != nodata)
    for from_id in class_ids:
        row = {"from_class": from_id}
        for to_id in class_ids:
            row[f"to_{to_id}"] = int(np.sum(valid & (epoch_a == from_id) & (epoch_b == to_id)))
        rows.append(row)
    return pd.DataFrame(rows)


def transition_long_table(epoch_a: np.ndarray, epoch_b: np.ndarray, class_ids: list[int], nodata: int = 0) -> pd.DataFrame:
    """Return transitions in long table format."""
    valid = (epoch_a != nodata) & (epoch_b != nodata)
    records = []
    for from_id in class_ids:
        for to_id in class_ids:
            records.append({
                "from_class": from_id,
                "to_class": to_id,
                "pixel_count": int(np.sum(valid & (epoch_a == from_id) & (epoch_b == to_id))),
            })
    return pd.DataFrame(records)
