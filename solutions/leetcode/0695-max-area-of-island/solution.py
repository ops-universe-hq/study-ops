class Solution:
    def maxAreaOfIsland(self,grid):
        m,n=len(grid),len(grid[0])
        best=0
        for i in range(m):
            for j in range(n):
                if not grid[i][j]: continue
                stack=[(i,j)]
                area=0
                while stack:
                    a,b=stack.pop()
                    if 0<=a<m and 0<=b<n and grid[a][b]:
                        area+=1
                        grid[a][b]=0
                        stack.extend([(a+1,b),(a-1,b),(a,b+1),(a,b-1)])
                best=max(best,area)
        return best
