"""Run accuracy assessment if validation samples and classified rasters exist."""

from _script_utils import parse_config_arg, require_or_skip


def main() -> None:
    config, logger = parse_config_arg("Assess classification accuracy.")
    validation = config["classification"]["validation_samples_path"]
    if not require_or_skip(validation, logger, "Validation samples"):
        return
    logger.info("Validation samples found. Extract classified values and compute metrics.")


if __name__ == "__main__":
    main()
