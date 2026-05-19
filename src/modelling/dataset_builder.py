"""Modelling dataset creation helpers."""

from __future__ import annotations

import pandas as pd


def build_binary_target(df: pd.DataFrame, from_class: str, to_class: str, from_col: str = "from_class", to_col: str = "to_class") -> pd.Series:
    """Create a binary transition target from transition labels."""
    return ((df[from_col] == from_class) & (df[to_col] == to_class)).astype(int)


def split_features_target(df: pd.DataFrame, target_col: str):
    """Split a DataFrame into X and y."""
    return df.drop(columns=[target_col]), df[target_col]
