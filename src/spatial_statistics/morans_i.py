"""Moran's I wrapper."""

from __future__ import annotations


def morans_i(values, weights):
    """Run Moran's I if PySAL dependencies are installed."""
    try:
        from esda.moran import Moran
    except ImportError:
        return {"status": "skipped", "reason": "esda/libpysal is not installed."}
    result = Moran(values, weights)
    return {"I": float(result.I), "p_sim": float(result.p_sim), "z_sim": float(result.z_sim)}
