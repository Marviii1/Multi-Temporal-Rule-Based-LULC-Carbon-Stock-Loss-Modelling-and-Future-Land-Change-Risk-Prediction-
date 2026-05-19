"""Logging setup for scripts."""

from __future__ import annotations

import logging
from pathlib import Path

from src.config import resolve_path


def setup_logging(config: dict | None = None, name: str = "landchange") -> logging.Logger:
    """Configure console and optional file logging."""
    logging_cfg = (config or {}).get("logging", {})
    level_name = logging_cfg.get("level", "INFO")
    level = getattr(logging, str(level_name).upper(), logging.INFO)

    logger = logging.getLogger(name)
    logger.setLevel(level)
    logger.handlers.clear()
    logger.propagate = False

    formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(name)s | %(message)s")
    stream_handler = logging.StreamHandler()
    stream_handler.setFormatter(formatter)
    logger.addHandler(stream_handler)

    if logging_cfg.get("log_to_file", True):
        log_path = resolve_path(logging_cfg.get("log_file", "outputs/reports/logs/project.log"))
        Path(log_path).parent.mkdir(parents=True, exist_ok=True)
        file_handler = logging.FileHandler(log_path, encoding="utf-8")
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger
