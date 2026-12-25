#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'cavityMap' function below.
#
# The function is expected to return a STRING_ARRAY.
# The function accepts STRING_ARRAY grid as parameter.
#

def cavityMap(grid):
    n = len(grid)
    if n <= 2:
        return grid

    # Convert grid to a list of lists of characters for easy modification
    matrix = [list(row) for row in grid]

    for i in range(1, n - 1):
        for j in range(1, n - 1):
            val = matrix[i][j]
            if val != 'X':
                if (val > matrix[i-1][j] and
                    val > matrix[i+1][j] and
                    val > matrix[i][j-1] and
                    val > matrix[i][j+1]):
                    # Mark temporarily or we can just update a separate list of cavities
                    pass

    # To avoid using a cell that was just turned into 'X' in the comparison for neighbors,
    # we should check against the original values or do the check first, then replace.
    cavities = []
    for i in range(1, n - 1):
        for j in range(1, n - 1):
            val = grid[i][j]
            if (val > grid[i-1][j] and
                val > grid[i+1][j] and
                val > grid[i][j-1] and
                val > grid[i][j+1]):
                cavities.append((i, j))

    for i, j in cavities:
        matrix[i][j] = 'X'

    return ["".join(row) for row in matrix]

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    grid = []

    for _ in range(n):
        grid_item = input()
        grid.append(grid_item)

    result = cavityMap(grid)

    fptr.write('\n'.join(result))
    fptr.write('\n')

    fptr.close()
