import numpy as np

from src.remote_sensing.indices import ndvi, ndbi, savi


def test_ndvi_formula():
    nir = np.array([0.8, 0.4])
    red = np.array([0.2, 0.2])
    result = ndvi(nir, red)
    np.testing.assert_allclose(result, np.array([0.6, 0.3333333333]), rtol=1e-6)


def test_ndbi_formula():
    swir = np.array([0.5])
    nir = np.array([0.3])
    np.testing.assert_allclose(ndbi(swir, nir), np.array([0.25]), rtol=1e-6)


def test_savi_formula():
    nir = np.array([0.8])
    red = np.array([0.2])
    np.testing.assert_allclose(savi(nir, red, l=0.5), np.array([0.6]), rtol=1e-6)
