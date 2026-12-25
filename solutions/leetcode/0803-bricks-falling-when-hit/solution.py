class Solution:
    def hitBricks(self, grid, hits):
        m,n = len(grid),len(grid[0])
        for i,j in hits:
            grid[i][j] -= 1
        def fill(i,j):
            if grid[i][j]!=1:
                return 0
            grid[i][j] = 2
            q = [(i,j)]
            for a,b in q:
                for x,y in ((a-1,b),(a+1,b),(a,b-1),(a,b+1)):
                    if 0<=x<m and 0<=y<n and grid[x][y]==1:
                        grid[x][y] = 2
                        q.append((x,y))
            return len(q)
        for j in range(n):
            fill(0,j)
        ans = []
        for i,j in reversed(hits):
            grid[i][j] += 1
            near = ((i-1,j),(i+1,j),(i,j-1),(i,j+1))
            ok = i==0 or any(grid[x][y]==2 for x,y in near if 0<=x<m and 0<=y<n)
            ans.append(max(0,fill(i,j)-1) if ok else 0)
        return ans[::-1]
