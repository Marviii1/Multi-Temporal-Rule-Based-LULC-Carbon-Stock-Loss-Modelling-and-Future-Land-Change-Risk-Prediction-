"""Distance driver layer placeholders."""

from __future__ import annotations


def distance_to_features_message(feature_path: str, output_path: str) -> str:
    """Describe a distance raster operation without running it."""
    return f"Prepare Euclidean distance raster from {feature_path} to {output_path}."


def distance_to_roads(roads_path: str, output_path: str) -> str:
    """Describe distance-to-roads layer creation."""
    return distance_to_features_message(roads_path, output_path)


def distance_to_settlements(settlements_path: str, output_path: str) -> str:
    """Describe distance-to-settlements layer creation."""
    return distance_to_features_message(settlements_path, output_path)


def distance_to_builtup(builtup_path: str, output_path: str) -> str:
    """Describe distance-to-built-up layer creation."""
    return distance_to_features_message(builtup_path, output_path)


def distance_to_forest_edge(forest_edge_path: str, output_path: str) -> str:
    """Describe distance-to-forest-edge layer creation."""
    return distance_to_features_message(forest_edge_path, output_path)
