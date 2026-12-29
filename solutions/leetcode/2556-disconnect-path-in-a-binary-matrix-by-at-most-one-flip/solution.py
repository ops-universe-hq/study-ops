class Solution:
    def isPossibleToCutPath(self, grid):
        m,n = len(grid),len(grid[0])
        for i in range(m):
            for j in range(n):
                if i+j and not ((i and grid[i-1][j]) or (j and grid[i][j-1])):
                    grid[i][j] = 0
        if not grid[-1][-1]:
            return True
        counts = [0]*(m+n-1)
        for i in range(m-1,-1,-1):
            for j in range(n-1,-1,-1):
                if i+j<m+n-2 and not ((i+1<m and grid[i+1][j]) or (j+1<n and grid[i][j+1])):
                    grid[i][j] = 0
                counts[i+j] += grid[i][j]
        return 1 in counts[1:-1]
