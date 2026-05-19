import numpy as np

from src.carbon.co2_equivalent import carbon_to_co2e
from src.carbon.stock_estimation import carbon_stock_per_pixel


def test_carbon_stock_per_pixel():
    lulc = np.array([[1, 2], [0, 1]])
    stock = carbon_stock_per_pixel(lulc, {1: 10, 2: 5}, pixel_area_ha=0.09, nodata=0)
    np.testing.assert_allclose(stock[0, 0], 0.9)
    np.testing.assert_allclose(stock[0, 1], 0.45)
    assert np.isnan(stock[1, 0])


def test_co2e_conversion():
    assert round(carbon_to_co2e(12), 2) == 44.0
