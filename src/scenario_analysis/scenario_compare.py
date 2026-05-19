"""Scenario comparison tables."""

from __future__ import annotations

import numpy as np
import pandas as pd


def compare_scenarios(scenarios: dict[str, np.ndarray]) -> pd.DataFrame:
    """Summarise scenario arrays using basic risk statistics."""
    rows = []
    for name, arr in scenarios.items():
        rows.append({
            "scenario": name,
            "mean_risk": float(np.nanmean(arr)),
            "max_risk": float(np.nanmax(arr)),
            "high_risk_pixels": int(np.nansum(arr >= 0.7)),
        })
    return pd.DataFrame(rows)
