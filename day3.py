import numpy as np
from collections import defaultdict

with open("input3.txt") as f:
    lines = f.read().splitlines()

grid = np.array([list(line) for line in lines])   # shape (n_rows, n_cols)

rows, cols = np.where(grid == '#')   # indices of every '#'
trees = {(int(r), int(c)) for r, c in zip(rows, cols)}

# columns of every '#' on each row, so we can form candidate top sides
by_row = defaultdict(list)
for r, c in trees:
    by_row[r].append(c)


def count_squares(trees, by_row):
    count = 0

    for top, cols_in_row in by_row.items():
        cols_in_row.sort()
        # every pair of '#' on this row is a possible top side
        for i, left in enumerate(cols_in_row):
            for right in cols_in_row[i + 1:]:
                side = right - left
                bottom = top + side
                # the other two corners must also be '#'
                if (bottom, left) in trees and (bottom, right) in trees:
                    count += 1

    return count


print(count_squares(trees, by_row))
