"""Estimate carbon stock and loss when LULC rasters exist."""

from src.carbon.carbon_lookup import class_density_lookup
from src.carbon.carbon_loss import carbon_loss_between_epochs
from src.carbon.co2_equivalent import carbon_to_co2e
from src.carbon.stock_estimation import carbon_stock_per_pixel, summarize_carbon_by_class
from src.config import load_yaml, resolve_path
from src.utils.raster_utils import pixel_area_hectares, read_raster
from _script_utils import parse_config_arg
import numpy as np


def main() -> None:
    config, logger = parse_config_arg("Estimate carbon stocks.")
    years = config["epochs"]["selected_years"]
    schema = load_yaml("config/lulc_schema.yml")
    coeffs = load_yaml("config/carbon_coefficients.yml")
    lookup = class_density_lookup(schema, coeffs)
    stocks = {}
    for year in years:
        lulc_path = resolve_path("data/processed/lulc") / f"lulc_{year}.tif"
        if not lulc_path.exists():
            logger.warning("LULC raster is missing. Expected: %s", lulc_path)
            continue
        lulc, profile = read_raster(lulc_path, masked=False)
        stock = carbon_stock_per_pixel(
            lulc, lookup, pixel_area_hectares(profile), nodata=config["spatial"]["nodata_int"]
        )
        stocks[year] = stock
        summary = summarize_carbon_by_class(lulc, stock, list(lookup))
        out = resolve_path("data/processed/carbon") / f"carbon_stock_{year}.csv"
        out.parent.mkdir(parents=True, exist_ok=True)
        summary.to_csv(out, index=False)
        logger.info("Wrote carbon stock summary: %s", out)

    for start_year, end_year in config.get("change_detection", {}).get("periods", []):
        if start_year not in stocks or end_year not in stocks:
            continue
        loss = carbon_loss_between_epochs(stocks[start_year], stocks[end_year])
        mg_c = float(np.nansum(loss))
        out = resolve_path("data/processed/carbon") / f"carbon_loss_{start_year}_{end_year}.csv"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(
            "period,carbon_loss_mg_c,carbon_loss_mg_co2e\n"
            f"{start_year}-{end_year},{mg_c},{carbon_to_co2e(mg_c, coeffs.get('co2_conversion_factor', 44 / 12))}\n",
            encoding="utf-8",
        )
        logger.info("Wrote carbon loss summary: %s", out)


if __name__ == "__main__":
    main()
