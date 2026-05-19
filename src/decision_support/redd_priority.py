"""REDD+ and conservation priority mapping."""

from __future__ import annotations

from src.decision_support.weights import weighted_overlay


def redd_priority(criteria: dict, weights: dict):
    """Build a REDD+/conservation priority score."""
    return weighted_overlay(criteria, weights)
