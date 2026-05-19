"""Compatibility wrapper for final output generation."""

from __future__ import annotations

from pathlib import Path
import runpy


def main() -> None:
    runpy.run_path(str(Path(__file__).with_name("14_generate_outputs.py")), run_name="__main__")


if __name__ == "__main__":
    main()
