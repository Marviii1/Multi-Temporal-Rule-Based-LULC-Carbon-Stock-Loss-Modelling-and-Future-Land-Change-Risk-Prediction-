"""Sustainable land-use control priority mapping."""

from __future__ import annotations

from src.decision_support.weights import weighted_overlay


def landuse_control_priority(criteria: dict, weights: dict):
    """Build a sustainable land-use control priority score."""
    return weighted_overlay(criteria, weights)
