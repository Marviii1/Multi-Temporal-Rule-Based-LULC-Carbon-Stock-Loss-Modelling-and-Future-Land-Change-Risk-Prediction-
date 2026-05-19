"""LISA cluster wrapper."""

from __future__ import annotations


def lisa_clusters(values, weights):
    """Run local Moran LISA if PySAL dependencies are installed."""
    try:
        from esda.moran import Moran_Local
    except ImportError:
        return {"status": "skipped", "reason": "esda/libpysal is not installed."}
    result = Moran_Local(values, weights)
    return {"q": result.q.tolist(), "p_sim": result.p_sim.tolist(), "Is": result.Is.tolist()}
