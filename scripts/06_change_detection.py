"""Run post-classification change detection."""

from src.change_detection.transition_matrix import transition_matrix
from src.config import load_yaml, resolve_path
from src.utils.raster_utils import read_raster
from _script_utils import parse_config_arg


def main() -> None:
    config, logger = parse_config_arg("Run change detection.")
    lulc_dir = resolve_path("data/processed/lulc")
    schema = load_yaml("config/lulc_schema.yml")
    class_ids = [int(c["id"]) for c in schema["classes"]]
    periods = config.get("change_detection", {}).get(
        "periods", [[2002, 2015], [2015, 2025], [2002, 2025]]
    )
    wrote_any = False
    for start_year, end_year in periods:
        a_path = lulc_dir / f"lulc_{start_year}.tif"
        b_path = lulc_dir / f"lulc_{end_year}.tif"
        if not a_path.exists() or not b_path.exists():
            logger.warning("Classified rasters are missing. Expected: %s and %s", a_path, b_path)
            continue
        a, _ = read_raster(a_path, masked=False)
        b, _ = read_raster(b_path, masked=False)
        matrix = transition_matrix(a, b, class_ids, nodata=config["spatial"]["nodata_int"])
        out = resolve_path("data/processed/transition_matrices") / f"transition_{start_year}_{end_year}.csv"
        out.parent.mkdir(parents=True, exist_ok=True)
        matrix.to_csv(out, index=False)
        logger.info("Wrote transition matrix: %s", out)
        wrote_any = True
    if not wrote_any:
        logger.info("No change-detection outputs were created because required LULC rasters are unavailable.")


if __name__ == "__main__":
    main()
