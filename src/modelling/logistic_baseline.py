"""Logistic regression baseline model."""

from __future__ import annotations


def train_logistic_regression(X, y, class_weight: str | dict | None = "balanced"):
    """Train a logistic regression baseline."""
    from sklearn.linear_model import LogisticRegression

    model = LogisticRegression(max_iter=1000, class_weight=class_weight)
    model.fit(X, y)
    return model
