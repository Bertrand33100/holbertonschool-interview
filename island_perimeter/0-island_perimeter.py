#!/usr/bin/python3
"""Calculate the perimeter of an island in a grid."""


def island_perimeter(grid):
    """Return the perimeter of the island described by ``grid``.

    Each land cell contributes one unit for each side that borders water
    or the edge of the grid.
    """
    perimeter = 0
    height = len(grid)

    for row in range(height):
        for column in range(len(grid[row])):
            if grid[row][column] != 1:
                continue

            if row == 0 or grid[row - 1][column] == 0:
                perimeter += 1
            if row == height - 1 or grid[row + 1][column] == 0:
                perimeter += 1
            if column == 0 or grid[row][column - 1] == 0:
                perimeter += 1
            if column == len(grid[row]) - 1 or grid[row][column + 1] == 0:
                perimeter += 1

    return perimeter
