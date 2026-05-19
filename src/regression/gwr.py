"""GWR wrapper with graceful optional dependency handling."""

from __future__ import annotations


def run_gwr(coords, y, X, bandwidth=None):
    """Run GWR if mgwr is installed."""
    try:
        from mgwr.gwr import GWR
        from mgwr.sel_bw import Sel_BW
    except ImportError:
        return {"status": "skipped", "reason": "mgwr is not installed."}
    bw = bandwidth or Sel_BW(coords, y, X).search()
    return GWR(coords, y, X, bw).fit()
