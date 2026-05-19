"""Generate dashboard, GIS, table, report, and cartographic layout exports."""

from __future__ import annotations

from _script_utils import parse_config_arg


def main() -> None:
    config, logger = parse_config_arg("Generate final outputs.")
    logger.info("Expected output folders: maps, figures, tables, reports, cartographic_layouts.")
    logger.warning("No analytical outputs are fabricated. Run upstream workflow steps with real inputs first.")
    logger.info("Output root: %s", config["paths"]["outputs"])


if __name__ == "__main__":
    main()
