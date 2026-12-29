class Solution:
    def specialGrid(self, n):
        grid = [[0]]
        for _ in range(n):
            size = len(grid)**2
            top = [[v+3*size for v in row]+row for row in grid]
            bottom = [[v+2*size for v in row]+[v+size for v in row] for row in grid]
            grid = top+bottom
        return grid
