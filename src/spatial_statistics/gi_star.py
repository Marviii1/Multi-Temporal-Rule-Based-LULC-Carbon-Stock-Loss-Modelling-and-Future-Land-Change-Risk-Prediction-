"""Getis-Ord Gi* wrapper."""

from __future__ import annotations


def gi_star(values, weights):
    """Run Getis-Ord local G statistic if PySAL dependencies are installed."""
    try:
        from esda.getisord import G_Local
    except ImportError:
        return {"status": "skipped", "reason": "esda/libpysal is not installed."}
    result = G_Local(values, weights)
    return {"Zs": result.Zs.tolist(), "p_sim": result.p_sim.tolist()}
