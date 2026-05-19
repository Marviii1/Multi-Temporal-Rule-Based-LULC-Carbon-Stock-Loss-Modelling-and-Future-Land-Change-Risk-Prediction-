"""Prepare spatial driver layers for future risk and driver analysis."""

from __future__ import annotations

from _script_utils import parse_config_arg
from src.config import resolve_path


DRIVER_INPUTS = {
    "roads": "data/raw/roads",
    "settlements": "data/raw/settlements",
    "dem": "data/raw/dem",
    "population": "data/raw/population",
    "protected_areas": "data/raw/protected_areas",
    "rainfall_optional": "data/raw/rainfall",
}


def main() -> None:
    _, logger = parse_config_arg("Prepare driver layers.")
    for label, path in DRIVER_INPUTS.items():
        resolved = resolve_path(path)
        if not resolved.exists() or not any(resolved.iterdir()):
            logger.warning("%s input is missing or empty. Expected folder: %s", label, resolved)
    logger.info("Distance, terrain, population, protected-area, and rainfall layers are skipped until source data is supplied.")


if __name__ == "__main__":
    main()
