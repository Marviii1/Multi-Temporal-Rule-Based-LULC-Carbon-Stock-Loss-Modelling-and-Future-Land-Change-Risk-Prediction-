"""Run Moran's I, LISA, and Getis-Ord Gi* hotspot analysis when inputs exist."""

from __future__ import annotations

from _script_utils import parse_config_arg


def main() -> None:
    config, logger = parse_config_arg("Run spatial hotspot analysis.")
    logger.info("Configured epochs: %s", config["epochs"]["selected_years"])
    logger.warning(
        "Hotspot inputs are not generated yet. Expected change and carbon rasters under data/processed/."
    )
    logger.info("This safe entrypoint does not fabricate hotspot outputs.")


if __name__ == "__main__":
    main()
