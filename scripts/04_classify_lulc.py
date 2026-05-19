"""Compatibility wrapper for rule-based LULC classification."""

from __future__ import annotations

from pathlib import Path
import runpy


def main() -> None:
    target = Path(__file__).with_name("04_rule_based_lulc_classification.py")
    runpy.run_path(str(target), run_name="__main__")


if __name__ == "__main__":
    main()
