"""Run business-as-usual, conservation, and development-pressure scenarios."""

from __future__ import annotations

from _script_utils import parse_config_arg
from src.config import resolve_path


def main() -> None:
    _, logger = parse_config_arg("Run scenario modelling.")
    risk_dir = resolve_path("data/processed/predictions")
    if not risk_dir.exists() or not list(risk_dir.glob("*.tif")):
        logger.warning("Risk probability maps are missing. Expected GeoTIFFs in: %s", risk_dir)
        logger.info("Scenario rasters are not fabricated by this scaffold.")
        return
    logger.info("Apply business-as-usual, conservation intervention, and development pressure/road expansion scenario functions.")


if __name__ == "__main__":
    main()
