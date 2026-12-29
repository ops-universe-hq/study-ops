class Solution:
    def findBall(self,grid):
        n=len(grid[0])
        def drop(i):
            for row in grid:
                j=i+row[i]
                if j<0 or j>=n or row[j]!=row[i]: return -1
                i=j
            return i
        return [drop(i) for i in range(n)]
