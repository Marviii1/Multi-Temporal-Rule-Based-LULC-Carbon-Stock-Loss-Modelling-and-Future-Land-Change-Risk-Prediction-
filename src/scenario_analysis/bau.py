"""Business-as-usual scenario."""

from __future__ import annotations

import numpy as np


def business_as_usual(risk: np.ndarray, multiplier: float = 1.0) -> np.ndarray:
    """Apply BAU risk multiplier and clip to [0, 1]."""
    return np.clip(risk * multiplier, 0, 1)
