"""Optional XGBoost model wrapper."""

from __future__ import annotations


def train_xgboost_classifier(X, y, params: dict | None = None):
    """Train XGBoost if it is installed; otherwise return a skip message."""
    try:
        from xgboost import XGBClassifier
    except ImportError:
        return {"status": "skipped", "reason": "xgboost is not installed."}
    model = XGBClassifier(**(params or {}))
    model.fit(X, y)
    return model
