class Solution:
    def minimumMoves(self, grid):
        n = len(grid)
        q = [(0,0,0,0)]
        seen = {(0,0,0)}
        def free(i,j):
            return i<n and j<n and not grid[i][j]
        for i,j,v,d in q:
            if (i,j,v)==(n-1,n-2,0):
                return d
            for a,b,w in ((i+1,j,v),(i,j+1,v),(i,j,1-v)):
                if (a,b,w) in seen:
                    continue
                if not free(a,b) or not free(a+w,b+1-w):
                    continue
                if v!=w and not free(i+1,j+1):
                    continue
                seen.add((a,b,w))
                q.append((a,b,w,d+1))
        return -1
