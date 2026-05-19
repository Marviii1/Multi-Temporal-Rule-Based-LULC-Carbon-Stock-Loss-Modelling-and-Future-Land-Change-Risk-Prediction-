"""Run spatial driver analysis after prepared driver layers and samples exist."""

from __future__ import annotations

from _script_utils import parse_config_arg


def main() -> None:
    _, logger = parse_config_arg("Run spatial driver analysis.")
    logger.info("Driver candidates include roads, settlements, built-up areas, forest edge, slope, elevation, population density, protected areas, and rainfall if available.")
    logger.warning("No heavy regression is executed by this scaffold. Prepare response samples before running driver analysis.")


if __name__ == "__main__":
    main()
