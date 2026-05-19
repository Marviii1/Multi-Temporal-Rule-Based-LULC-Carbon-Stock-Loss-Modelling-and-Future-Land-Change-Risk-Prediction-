"""Compatibility wrapper for driver layer preparation."""

from __future__ import annotations

from pathlib import Path
import runpy


def main() -> None:
    runpy.run_path(str(Path(__file__).with_name("09_prepare_driver_layers.py")), run_name="__main__")


if __name__ == "__main__":
    main()
