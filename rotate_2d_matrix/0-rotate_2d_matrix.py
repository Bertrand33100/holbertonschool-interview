#!/usr/bin/python3
"""Rotate a 2D matrix 90 degrees clockwise."""


def rotate_2d_matrix(matrix):
    """Rotate ``matrix`` in place."""
    size = len(matrix)

    for row in range(size):
        for column in range(row + 1, size):
            matrix[row][column], matrix[column][row] = (
                matrix[column][row],
                matrix[row][column],
            )

    for row in matrix:
        row.reverse()
