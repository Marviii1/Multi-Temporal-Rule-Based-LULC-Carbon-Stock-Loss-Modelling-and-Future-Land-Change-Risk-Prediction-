"""Describe expected GEE exports without downloading data."""

from _script_utils import parse_config_arg, require_or_skip
from src.remote_sensing.gee_download import describe_expected_exports


def main() -> None:
    config, logger = parse_config_arg("Prepare safe GEE export descriptions.")
    boundary = config["study_area"]["boundary_path"]
    require_or_skip(boundary, logger, "Study area boundary")
    for task in describe_expected_exports(config):
        logger.info(task)
    logger.info("No data downloaded. Configure and run exports manually when ready.")


if __name__ == "__main__":
    main()
