import numpy as np
from itertools import combinations

with open("day3_ex.txt") as f:
    lines = f.read().splitlines()

grid = np.array([list(line) for line in lines])   # shape (n_rows, n_cols)

rows, cols = np.where(grid == '#')   # indices of every '#'


def side_length(a, b):
    """Grid-step distance between two (row, col) points on a straight side."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


# SQUARE - takes row and column values
def square(rows, cols):
    # HAS 4 POINTS
    if len(rows) != 4 or len(cols) != 4:
        return False

    top, bottom = int(rows.min()), int(rows.max())
    left, right = int(cols.min()), int(cols.max())

    top_left     = (top, left)
    top_right    = (top, right)
    bottom_left  = (bottom, left)
    bottom_right = (bottom, right)

    found = {(int(r), int(c)) for r, c in zip(rows, cols)}
    corners = {top_left, top_right, bottom_left, bottom_right}
    if found != corners:
        return False

    # SIDE IS DISTANCE BETWEEN POINTS
    top_side    = side_length(top_left, top_right)
    bottom_side = side_length(bottom_left, bottom_right)
    left_side   = side_length(top_left, bottom_left)
    right_side  = side_length(top_right, bottom_right)

    # EQUAL DISTANCE BETWEEN ALL POINTS
    sides = {top_side, bottom_side, left_side, right_side}
    return len(sides) == 1 and top_side > 0


def count_squares(rows, cols):
    points = [(int(r), int(c)) for r, c in zip(rows, cols)]
    squares = []

    # square() checks one group of 4 points, so try every group of 4 '#'
    for combo in combinations(points, 4):
        combo_rows = np.array([r for r, c in combo])
        combo_cols = np.array([c for r, c in combo])
        if square(combo_rows, combo_cols):
            squares.append(combo)

    return squares


squares = count_squares(rows, cols)
print(len(squares))
print(squares)
