class Solution:
    def numEnclaves(self,grid):
        m,n=len(grid),len(grid[0])
        stack=[(i,j) for i in range(m) for j in (0,n-1)]
        stack.extend((i,j) for j in range(n) for i in (0,m-1))
        while stack:
            i,j=stack.pop()
            if 0<=i<m and 0<=j<n and grid[i][j]:
                grid[i][j]=0
                stack.extend(((i+1,j),(i-1,j),(i,j+1),(i,j-1)))
        return sum(map(sum,grid))
