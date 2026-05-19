"""Train future deforestation and built-up expansion risk models."""

from __future__ import annotations

from _script_utils import parse_config_arg
from src.config import resolve_path


def main() -> None:
    config, logger = parse_config_arg("Train future land-change risk models.")
    dataset = resolve_path("data/interim/driver_layers/modelling_dataset.csv")
    if not dataset.exists():
        logger.warning("Modelling dataset is missing. Expected: %s", dataset)
        logger.info("Training is skipped until observed transitions and driver stacks are available.")
        return
    logger.info("Machine learning is used here for risk prediction, not for main LULC classification.")
    logger.info("Configured model output root: %s", config.get("paths", {}).get("models", "models"))


if __name__ == "__main__":
    main()
