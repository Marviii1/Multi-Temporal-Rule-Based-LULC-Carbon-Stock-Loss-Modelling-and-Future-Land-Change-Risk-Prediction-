"""Carbon loss calculations."""

from __future__ import annotations

import numpy as np
import pandas as pd


def carbon_loss_between_epochs(stock_a: np.ndarray, stock_b: np.ndarray) -> np.ndarray:
    """Return positive carbon losses from epoch A to B."""
    if stock_a.shape != stock_b.shape:
        raise ValueError("Carbon stock rasters must have the same shape.")
    return np.maximum(stock_a - stock_b, 0)


def summarize_loss_by_transition(transition: np.ndarray, carbon_loss: np.ndarray) -> pd.DataFrame:
    """Summarise carbon loss by transition code."""
    records = []
    for code in np.unique(transition[np.isfinite(transition)]):
        mask = transition == code
        records.append({"transition_code": int(code), "carbon_loss_mg_c": float(np.nansum(carbon_loss[mask]))})
    return pd.DataFrame(records)
