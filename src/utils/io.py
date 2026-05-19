"""Generic input/output helpers."""

from __future__ import annotations

from pathlib import Path

import pandas as pd


def ensure_parent(path: str | Path) -> Path:
    """Create a file's parent directory and return the path."""
    resolved = Path(path)
    resolved.parent.mkdir(parents=True, exist_ok=True)
    return resolved


def write_csv(df: pd.DataFrame, path: str | Path) -> Path:
    """Write a DataFrame to CSV."""
    output = ensure_parent(path)
    df.to_csv(output, index=False)
    return output
