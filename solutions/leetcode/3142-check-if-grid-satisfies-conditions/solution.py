class Solution:
    def satisfiesConditions(self, grid):
        first = grid[0]
        return all(row == first for row in grid) and all(a != b for a,b in zip(first,first[1:]))
