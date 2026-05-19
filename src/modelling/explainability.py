"""Model explainability helpers."""

from __future__ import annotations

import pandas as pd


def feature_importance_table(model, feature_names: list[str]) -> pd.DataFrame:
    """Return feature importances if supported by the fitted model."""
    importances = getattr(model, "feature_importances_", None)
    if importances is None:
        return pd.DataFrame(columns=["feature", "importance"])
    return pd.DataFrame({"feature": feature_names, "importance": importances}).sort_values("importance", ascending=False)
