"""Carbon stock calculations."""

from __future__ import annotations

import numpy as np
import pandas as pd


def carbon_stock_per_pixel(lulc: np.ndarray, density_lookup: dict[int, float], pixel_area_ha: float, nodata: int = 0) -> np.ndarray:
    """Convert LULC classes to Mg C per pixel."""
    out = np.zeros(lulc.shape, dtype=float)
    for class_id, density in density_lookup.items():
        out[lulc == class_id] = density * pixel_area_ha
    out[lulc == nodata] = np.nan
    return out


def summarize_carbon_by_class(lulc: np.ndarray, carbon_stock: np.ndarray, class_ids: list[int]) -> pd.DataFrame:
    """Summarise carbon stock by class."""
    records = []
    for class_id in class_ids:
        mask = lulc == class_id
        records.append({
            "class_id": class_id,
            "pixel_count": int(mask.sum()),
            "carbon_mg_c": float(np.nansum(carbon_stock[mask])),
        })
    return pd.DataFrame(records)
