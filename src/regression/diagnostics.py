"""Regression diagnostics helpers."""

from __future__ import annotations


def model_diagnostics(result) -> dict:
    """Extract common diagnostics from a statsmodels-like result."""
    return {
        "r_squared": float(getattr(result, "rsquared", float("nan"))),
        "aic": float(getattr(result, "aic", float("nan"))),
        "bic": float(getattr(result, "bic", float("nan"))),
    }
