"""Random Forest classification utilities."""

from __future__ import annotations

from pathlib import Path

import joblib


def train_random_forest(X, y, params: dict | None = None):
    """Train a scikit-learn Random Forest classifier."""
    from sklearn.ensemble import RandomForestClassifier

    params = params or {}
    model = RandomForestClassifier(**params)
    model.fit(X, y)
    return model


def save_model(model, path: str | Path) -> Path:
    """Persist a fitted model with joblib."""
    output = Path(path)
    output.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, output)
    return output


def load_model(path: str | Path):
    """Load a persisted model."""
    return joblib.load(path)
