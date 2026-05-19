"""Conservation scenario."""

from __future__ import annotations

import numpy as np


def conservation_intervention(risk: np.ndarray, conservation_mask: np.ndarray, multiplier: float = 0.45) -> np.ndarray:
    """Reduce risk within conservation intervention areas."""
    adjusted = risk.copy().astype(float)
    adjusted[conservation_mask.astype(bool)] *= multiplier
    return np.clip(adjusted, 0, 1)
