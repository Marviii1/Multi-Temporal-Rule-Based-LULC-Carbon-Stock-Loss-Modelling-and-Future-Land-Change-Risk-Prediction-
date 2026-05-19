"""Validation helpers used by CLI scripts."""

from __future__ import annotations

from pathlib import Path


def missing_inputs(paths: list[str | Path]) -> list[Path]:
    """Return a list of paths that do not exist."""
    return [Path(p) for p in paths if not Path(p).exists()]


def explain_missing(path: str | Path, label: str) -> str:
    """Build a user-facing missing-input message."""
    return f"{label} is missing. Expected file or folder: {Path(path).resolve()}"
