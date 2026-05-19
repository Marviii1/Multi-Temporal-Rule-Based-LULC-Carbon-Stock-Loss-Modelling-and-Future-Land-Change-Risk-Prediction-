"""Rule-based LULC classification from spectral index rasters.

The functions here are intentionally small and testable. Raster I/O is optional
and only used by scripts when `rasterio` is available in the user's GIS
environment.
"""

from __future__ import annotations

from dataclasses import dataclass
import operator
from pathlib import Path
from typing import Any

import numpy as np


OPS = {
    ">": operator.gt,
    ">=": operator.ge,
    "<": operator.lt,
    "<=": operator.le,
    "==": operator.eq,
    "!=": operator.ne,
}


@dataclass(frozen=True)
class RuleAudit:
    """Summary of rule matches for one class."""

    class_name: str
    class_id: int
    matched_pixels: int
    assigned_pixels: int
    conflicted_pixels: int


def rules_for_epoch(rule_config: dict[str, Any], year: int | str | None = None) -> dict[str, Any]:
    """Return default rules merged with optional epoch-specific overrides."""
    rules = dict(rule_config.get("default_rules", {}))
    if year is None:
        return rules
    overrides = rule_config.get("epoch_overrides", {}).get(int(year), {}) or rule_config.get(
        "epoch_overrides", {}
    ).get(str(year), {})
    for class_name, override in (overrides or {}).items():
        rules[class_name] = override
    return rules


def _condition_mask(indices: dict[str, np.ndarray], condition: dict[str, Any]) -> np.ndarray:
    index_name = condition["index"].upper()
    if index_name not in indices:
        raise KeyError(f"Missing required index '{index_name}' for rule condition.")
    op = condition["op"]
    if op not in OPS:
        raise ValueError(f"Unsupported rule operator '{op}'.")
    return OPS[op](np.asarray(indices[index_name]), float(condition["value"]))


def generate_rule_masks(
    indices: dict[str, np.ndarray], rules: dict[str, Any]
) -> dict[str, np.ndarray]:
    """Generate a boolean mask for every configured class rule."""
    masks: dict[str, np.ndarray] = {}
    for class_name, rule in rules.items():
        all_conditions = rule.get("all", [])
        any_conditions = rule.get("any", [])
        if not all_conditions and not any_conditions:
            raise ValueError(f"Rule for '{class_name}' must define 'all' or 'any' conditions.")
        mask = None
        if all_conditions:
            parts = [_condition_mask(indices, condition) for condition in all_conditions]
            mask = np.logical_and.reduce(parts)
        if any_conditions:
            parts = [_condition_mask(indices, condition) for condition in any_conditions]
            any_mask = np.logical_or.reduce(parts)
            mask = any_mask if mask is None else mask & any_mask
        masks[class_name] = np.asarray(mask, dtype=bool)
    return masks


def classify_indices(
    indices: dict[str, np.ndarray],
    rule_config: dict[str, Any],
    year: int | str | None = None,
) -> tuple[np.ndarray, list[RuleAudit], np.ndarray]:
    """Classify spectral index arrays using configured threshold hierarchy.

    Returns the classified raster, an audit list, and a conflict-count array.
    """
    normalized = {name.upper(): np.asarray(values) for name, values in indices.items()}
    first = next(iter(normalized.values()))
    if any(arr.shape != first.shape for arr in normalized.values()):
        raise ValueError("All spectral index arrays must have the same shape.")

    rules = rules_for_epoch(rule_config, year)
    masks = generate_rule_masks(normalized, rules)
    priority_order = rule_config.get("priority_order", list(rules))
    class_ids = rule_config["class_ids"]
    unclassified_id = int(rule_config.get("unclassified_id", 255))

    classified = np.full(first.shape, unclassified_id, dtype=np.uint8)
    assigned = np.zeros(first.shape, dtype=bool)
    conflict_count = np.zeros(first.shape, dtype=np.uint8)
    for mask in masks.values():
        conflict_count += mask.astype(np.uint8)

    audits: list[RuleAudit] = []
    for class_name in priority_order:
        if class_name not in masks:
            continue
        class_id = int(class_ids[class_name])
        matched = masks[class_name]
        assignable = matched & ~assigned
        classified[assignable] = class_id
        assigned |= assignable
        audits.append(
            RuleAudit(
                class_name=class_name,
                class_id=class_id,
                matched_pixels=int(matched.sum()),
                assigned_pixels=int(assignable.sum()),
                conflicted_pixels=int((matched & (conflict_count > 1)).sum()),
            )
        )

    return classified, audits, conflict_count


def audit_to_records(audits: list[RuleAudit], classified: np.ndarray, unclassified_id: int) -> list[dict[str, int | str]]:
    """Convert audit dataclasses to a table-ready list of records."""
    records = [audit.__dict__ for audit in audits]
    records.append(
        {
            "class_name": "unclassified",
            "class_id": int(unclassified_id),
            "matched_pixels": int((classified == unclassified_id).sum()),
            "assigned_pixels": int((classified == unclassified_id).sum()),
            "conflicted_pixels": 0,
        }
    )
    return records


def classify_index_raster(
    index_raster_path: str | Path,
    output_path: str | Path,
    rule_config: dict[str, Any],
    year: int | str | None = None,
) -> tuple[Path, list[RuleAudit], np.ndarray]:
    """Classify a multiband index raster and export a single-band LULC raster."""
    import rasterio

    band_order = [name.upper() for name in rule_config["index_band_order"]]
    with rasterio.open(index_raster_path) as src:
        stack = src.read()
        profile = src.profile.copy()
    if stack.shape[0] < len(band_order):
        raise ValueError(
            f"Expected at least {len(band_order)} index bands {band_order}; found {stack.shape[0]}."
        )
    indices = {name: stack[i] for i, name in enumerate(band_order)}
    classified, audits, _ = classify_indices(indices, rule_config, year=year)
    profile.update(count=1, dtype="uint8", nodata=int(rule_config.get("nodata_id", 0)))
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with rasterio.open(output_path, "w", **profile) as dst:
        dst.write(classified, 1)
    return output_path, audits, classified
