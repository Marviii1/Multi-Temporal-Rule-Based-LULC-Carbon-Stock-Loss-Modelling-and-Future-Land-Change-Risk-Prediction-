"""Accuracy assessment helpers."""

from __future__ import annotations


def classification_metrics(y_true, y_pred, labels=None) -> dict:
    """Compute common classification metrics."""
    from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

    return {
        "overall_accuracy": float(accuracy_score(y_true, y_pred)),
        "confusion_matrix": confusion_matrix(y_true, y_pred, labels=labels).tolist(),
        "classification_report": classification_report(y_true, y_pred, labels=labels, output_dict=True, zero_division=0),
    }
