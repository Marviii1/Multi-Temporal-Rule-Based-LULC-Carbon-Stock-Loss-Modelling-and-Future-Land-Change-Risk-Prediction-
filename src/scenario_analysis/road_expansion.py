"""Road expansion/development pressure scenario."""

from __future__ import annotations

import numpy as np


def road_expansion_pressure(risk: np.ndarray, road_buffer_mask: np.ndarray, multiplier: float = 1.35) -> np.ndarray:
    """Increase risk within road/development pressure buffers."""
    adjusted = risk.copy().astype(float)
    adjusted[road_buffer_mask.astype(bool)] *= multiplier
    return np.clip(adjusted, 0, 1)
