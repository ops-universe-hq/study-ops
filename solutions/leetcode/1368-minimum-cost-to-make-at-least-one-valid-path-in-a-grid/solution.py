class Solution:
    def minCost(self, grid):
        from collections import deque
        m,n = len(grid),len(grid[0])
        q = deque([(0,0,0)])
        seen = set()
        while q:
            i,j,d = q.popleft()
            if (i,j) in seen:
                continue
            if (i,j)==(m-1,n-1):
                return d
            seen.add((i,j))
            for k,(x,y) in enumerate(((i,j+1),(i,j-1),(i+1,j),(i-1,j)),1):
                if 0<=x<m and 0<=y<n:
                    if grid[i][j]==k:
                        q.appendleft((x,y,d))
                    else:
                        q.append((x,y,d+1))
        return -1
