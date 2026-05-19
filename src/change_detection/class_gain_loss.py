"""Class gain/loss/persistence calculations."""

from __future__ import annotations

import numpy as np
import pandas as pd


def class_gain_loss(epoch_a: np.ndarray, epoch_b: np.ndarray, class_ids: list[int], nodata: int = 0) -> pd.DataFrame:
    """Calculate gain, loss, and persistence in pixels for each class."""
    valid = (epoch_a != nodata) & (epoch_b != nodata)
    records = []
    for class_id in class_ids:
        persistence = int(np.sum(valid & (epoch_a == class_id) & (epoch_b == class_id)))
        loss = int(np.sum(valid & (epoch_a == class_id) & (epoch_b != class_id)))
        gain = int(np.sum(valid & (epoch_a != class_id) & (epoch_b == class_id)))
        records.append({"class_id": class_id, "persistence": persistence, "loss": loss, "gain": gain})
    return pd.DataFrame(records)
