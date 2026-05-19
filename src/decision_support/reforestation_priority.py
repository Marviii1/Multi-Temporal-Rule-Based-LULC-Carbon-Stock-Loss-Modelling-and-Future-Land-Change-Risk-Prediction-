"""Reforestation priority mapping."""

from __future__ import annotations

from src.decision_support.weights import weighted_overlay


def reforestation_priority(criteria: dict, weights: dict):
    """Build a reforestation priority score."""
    return weighted_overlay(criteria, weights)
