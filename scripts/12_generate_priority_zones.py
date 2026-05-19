"""Compatibility wrapper for priority map generation."""

from __future__ import annotations

from pathlib import Path
import runpy


def main() -> None:
    runpy.run_path(str(Path(__file__).with_name("13_generate_priority_maps.py")), run_name="__main__")


if __name__ == "__main__":
    main()
