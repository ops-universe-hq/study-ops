class Solution:
    def maxScore(self, grid):
        m,n = len(grid),len(grid[0])
        best = -float('inf')
        v = [0]*n
        for i,row in enumerate(grid):
            h = 0
            for j,x in enumerate(row):
                if i:
                    best = max(best,v[j]+x)
                if j:
                    best = max(best,h+x)
                if 0<i<m-1 and 0<j<n-1:
                    best = max(best,x)
                h = x+max(0,h)
                v[j] = x+max(0,v[j])
        return best
