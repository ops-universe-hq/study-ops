class Solution:
    def minCost(self,grid,k):
        m,n=len(grid),len(grid[0])
        d=[[inf]*n for _ in grid]
        d[0][0]=grid[0][0]
        for _ in range(k+1):
            a=[row[:] for row in d]
            for i in range(m):
                for indices in (range(n),range(n-1,-1,-1)):
                    v=inf
                    for j in indices:
                        v=min(d[i][j],v+grid[i][j])
                        if v<a[i][j]: a[i][j]=v
            for j in range(n):
                for indices in (range(m),range(m-1,-1,-1)):
                    v=inf
                    for i in indices:
                        v=min(d[i][j],v+grid[i][j])
                        if v<a[i][j]: a[i][j]=v
            if a==d: break
            d=a
        return d[-1][-1] if d[-1][-1]!=inf else -1
