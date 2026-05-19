import numpy as np

from src.classification.rule_based import classify_indices


def test_rule_hierarchy_assigns_water_before_wetland():
    config = {
        "class_ids": {"water": 6, "wetland": 5},
        "priority_order": ["water", "wetland"],
        "unclassified_id": 255,
        "default_rules": {
            "water": {"all": [{"index": "MNDWI", "op": ">", "value": 0.25}]},
            "wetland": {"all": [{"index": "MNDWI", "op": ">", "value": 0.05}]},
        },
    }
    indices = {"MNDWI": np.array([[0.30, 0.10, -0.10]])}
    classified, audits, conflicts = classify_indices(indices, config)
    np.testing.assert_array_equal(classified, np.array([[6, 5, 255]], dtype=np.uint8))
    assert audits[0].conflicted_pixels == 1
    assert conflicts[0, 0] == 2
