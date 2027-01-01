__file__
import numpy as np

with open("day3_ex.txt") as f:
    lines = f.read().splitlines()

grid = np.array([list(line) for line in lines])   # shape (n_rows, n_cols)

point = grid == '#'
point.shape          # same as grid — True where cell is '#'

grid[point]          # 1D array of all '#' characters
np.sum(point)        # count of '#'

rows, cols = np.where(grid == '#')   # indices of every '#'

print(rows, cols)

# SQUARE - takes row and column values
def square(rows, cols):
    pos1 = [rows[0], cols[0]]
    pos2 = [rows[0], cols[1]]
    pos3 = [rows[1], cols[0]]
    pos4 = [rows[1], cols[1]]

    print(pos1,pos2,pos3,pos4)
# HAS 4 POINTS
# SLIDE IS DISTANCE BETWEEN POINTS
# EQUAL DISTANCE BETWEEN ALL POINTS

square(rows, cols)
