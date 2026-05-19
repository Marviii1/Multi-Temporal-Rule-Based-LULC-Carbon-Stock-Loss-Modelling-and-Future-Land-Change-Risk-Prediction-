"""Preprocess imagery when source rasters are available."""

from pathlib import Path

from _script_utils import parse_config_arg, require_or_skip
from src.config import resolve_path


def main() -> None:
    config, logger = parse_config_arg("Preprocess imagery.")
    boundary = config["study_area"]["boundary_path"]
    if not require_or_skip(boundary, logger, "Study area boundary"):
        return
    raw = resolve_path(config["paths"]["raw"])
    rasters = list(raw.glob("landsat/**/*.tif")) + list(raw.glob("sentinel2/**/*.tif"))
    if not rasters:
        logger.warning("No raw imagery found under %s", raw)
        return
    logger.info("Found %d source rasters. Add clipping/compositing calls as needed.", len(rasters))
    Path(resolve_path("data/interim/clipped")).mkdir(parents=True, exist_ok=True)


if __name__ == "__main__":
    main()
