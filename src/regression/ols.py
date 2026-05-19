"""OLS regression wrapper."""

from __future__ import annotations


def run_ols(y, X):
    """Run OLS regression if statsmodels is installed."""
    try:
        import statsmodels.api as sm
    except ImportError:
        return {"status": "skipped", "reason": "statsmodels is not installed."}
    X_const = sm.add_constant(X)
    return sm.OLS(y, X_const).fit()
