# define what a square is
#

import numpy as np

with open("day3_ex.txt") as f:
    lines = f.read().splitlines()

grid = np.array([list(line) for line in lines])   # shape (n_rows, n_cols)

mask = grid == '#'
mask.shape          # same as grid — True where cell is '#'

grid[mask]          # 1D array of all '#' characters
np.sum(mask)        # count of '#'

rows, cols = np.where(grid == '#')   # indices of every '#'

print(rows, cols)
# rows[i], cols[i] is one position

# ch = "#"
# with open("day3_ex.txt") as f:
#     lines = f.read().splitlines()

# for line in lines:
#     first = line.find(ch)
#     if first == -1:
#         continue
#     last = line.find(ch, first + 1)
#     if last == -1:
#         continue
#     horiz = last - first + 1
#     print(horiz)
