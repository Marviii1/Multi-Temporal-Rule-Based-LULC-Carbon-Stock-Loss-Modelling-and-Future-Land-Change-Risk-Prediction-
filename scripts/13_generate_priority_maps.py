"""Generate REDD+, reforestation, and sustainable land-use control priority maps."""

from __future__ import annotations

from _script_utils import parse_config_arg
from src.config import resolve_path


def main() -> None:
    _, logger = parse_config_arg("Generate decision-support priority maps.")
    scenario_dir = resolve_path("data/processed/scenarios")
    if not scenario_dir.exists() or not list(scenario_dir.glob("*.tif")):
        logger.warning("Scenario rasters are missing. Expected GeoTIFFs in: %s", scenario_dir)
        logger.info("Weighted overlay is skipped until criteria rasters are supplied.")
        return
    logger.info("Generate REDD+, reforestation, and sustainable land-use control priority maps.")


if __name__ == "__main__":
    main()
