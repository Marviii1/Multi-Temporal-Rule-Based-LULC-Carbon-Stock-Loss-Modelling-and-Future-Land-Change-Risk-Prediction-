import numpy as np

from src.change_detection.transition_matrix import transition_codes, transition_matrix


def test_transition_codes():
    a = np.array([[1, 2], [1, 0]])
    b = np.array([[2, 2], [1, 0]])
    assert transition_codes(a, b).tolist() == [[102, 202], [101, 0]]


def test_transition_matrix_counts():
    a = np.array([[1, 2], [1, 0]])
    b = np.array([[2, 2], [1, 0]])
    matrix = transition_matrix(a, b, [1, 2], nodata=0)
    assert int(matrix.loc[matrix["from_class"] == 1, "to_1"].iloc[0]) == 1
    assert int(matrix.loc[matrix["from_class"] == 1, "to_2"].iloc[0]) == 1
    assert int(matrix.loc[matrix["from_class"] == 2, "to_2"].iloc[0]) == 1
