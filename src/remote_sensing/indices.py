"""Spectral index formulas."""

from __future__ import annotations

import numpy as np


EPS = 1e-10


def safe_divide(numerator, denominator):
    """Divide arrays while avoiding divide-by-zero warnings."""
    return np.divide(numerator, denominator + EPS)


def ndvi(nir, red):
    """Normalized Difference Vegetation Index."""
    return safe_divide(nir - red, nir + red)


def evi(nir, red, blue, g=2.5, c1=6.0, c2=7.5, l=1.0):
    """Enhanced Vegetation Index."""
    return g * safe_divide(nir - red, nir + c1 * red - c2 * blue + l)


def nbr(nir, swir2):
    """Normalized Burn Ratio for vegetation disturbance assessment."""
    return safe_divide(nir - swir2, nir + swir2)


def ndwi(green, nir):
    """McFeeters NDWI."""
    return safe_divide(green - nir, green + nir)


def mndwi(green, swir1):
    """Modified NDWI."""
    return safe_divide(green - swir1, green + swir1)


def ndbi(swir1, nir):
    """Normalized Difference Built-up Index."""
    return safe_divide(swir1 - nir, swir1 + nir)


def bsi(swir1, red, nir, blue):
    """Bare Soil Index."""
    return safe_divide((swir1 + red) - (nir + blue), (swir1 + red) + (nir + blue))


def savi(nir, red, l=0.5):
    """Soil Adjusted Vegetation Index."""
    return (1 + l) * safe_divide(nir - red, nir + red + l)


INDEX_FUNCTIONS = {
    "NDVI": ndvi,
    "EVI": evi,
    "NBR": nbr,
    "NDWI": ndwi,
    "MNDWI": mndwi,
    "NDBI": ndbi,
    "BSI": bsi,
    "SAVI": savi,
}
