"""Generate spectral indices from prepared reflectance bands."""

from _script_utils import parse_config_arg
from src.config import resolve_path
from src.remote_sensing.indices import INDEX_FUNCTIONS


def main() -> None:
    config, logger = parse_config_arg("Generate spectral indices.")
    composites = resolve_path(config.get("imagery", {}).get("composite_dir", "data/interim/composites"))
    pattern = config.get("imagery", {}).get("expected_composite_pattern", "{year}_composite.tif")
    missing = [composites / pattern.format(year=year) for year in config["epochs"]["selected_years"]]
    missing = [path for path in missing if not path.exists()]
    if missing:
        logger.warning("Composite rasters are missing. Expected examples: %s", ", ".join(map(str, missing)))
        logger.info("Supported indices: %s", ", ".join(INDEX_FUNCTIONS))
        return
    logger.info("Composite rasters found for all configured epochs.")
    logger.info("Implement sensor-specific band mapping before writing NDVI, EVI, NBR, NDWI, MNDWI, NDBI, BSI, and SAVI GeoTIFFs.")


if __name__ == "__main__":
    main()
