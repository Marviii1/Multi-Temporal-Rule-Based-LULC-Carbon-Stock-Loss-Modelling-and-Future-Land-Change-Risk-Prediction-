"""Compatibility wrapper for future risk model training."""

from __future__ import annotations

from pathlib import Path
import runpy


def main() -> None:
    runpy.run_path(str(Path(__file__).with_name("11_train_future_risk_models.py")), run_name="__main__")


if __name__ == "__main__":
    main()
