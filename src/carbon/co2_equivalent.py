"""CO2 equivalent conversions."""

from __future__ import annotations


def carbon_to_co2e(mg_c: float, conversion_factor: float = 44 / 12) -> float:
    """Convert Mg C to Mg CO2-equivalent."""
    return float(mg_c) * float(conversion_factor)
