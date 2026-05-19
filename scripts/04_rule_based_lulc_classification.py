"""Apply configurable spectral-index threshold rules to produce LULC maps."""

from __future__ import annotations

import csv

from _script_utils import expected_path, load_related_config, parse_config_arg, require_or_skip
from src.classification.rule_based import audit_to_records, classify_index_raster
from src.config import resolve_path


def main() -> None:
    config, logger = parse_config_arg("Rule-based LULC classification.")
    rule_config = load_related_config(
        config, ("classification", "rule_config_path"), "config/rule_based_classification.yml"
    )
    imagery = config.get("imagery", {})
    indices_dir = imagery.get("indices_dir", "data/interim/indices")
    pattern = imagery.get("expected_indices_pattern", "{year}_indices.tif")
    output_dir = resolve_path(config.get("classification", {}).get("output_dir", "data/processed/lulc"))
    audit_dir = resolve_path(config.get("classification", {}).get("audit_dir", "outputs/tables/rule_audits"))
    output_dir.mkdir(parents=True, exist_ok=True)
    audit_dir.mkdir(parents=True, exist_ok=True)

    for year in config["epochs"]["selected_years"]:
        index_path = expected_path(pattern, year, indices_dir)
        if not require_or_skip(index_path, logger, f"{year} spectral-index raster"):
            continue
        output_path = output_dir / f"lulc_{year}.tif"
        logger.info("Classifying %s -> %s", index_path, output_path)
        _, audits, classified = classify_index_raster(index_path, output_path, rule_config, year=year)
        audit_path = audit_dir / f"rule_audit_{year}.csv"
        records = audit_to_records(audits, classified, rule_config["unclassified_id"])
        with audit_path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(records[0]))
            writer.writeheader()
            writer.writerows(records)
        logger.info("Wrote rule audit table: %s", audit_path)


if __name__ == "__main__":
    main()
