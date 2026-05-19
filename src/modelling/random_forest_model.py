"""Random Forest risk model."""

from __future__ import annotations


def train_random_forest_classifier(X, y, params: dict | None = None):
    """Train a Random Forest classifier for risk prediction."""
    from sklearn.ensemble import RandomForestClassifier

    model = RandomForestClassifier(**(params or {}))
    model.fit(X, y)
    return model
