class Solution:
    def projectionArea(self, grid):
        top = sum(x>0 for row in grid for x in row)
        return top + sum(map(max,grid)) + sum(map(max,zip(*grid)))
