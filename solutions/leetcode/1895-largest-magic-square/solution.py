class Solution:
    def largestMagicSquare(self,grid):
        m,n=len(grid),len(grid[0])
        def good(i,j,k):
            a=[r[j:j+k] for r in grid[i:i+k]]
            v=sum(a[0])
            if any(sum(r)!=v for r in a): return False
            if any(sum(r)!=v for r in zip(*a)): return False
            if sum(a[t][t] for t in range(k))!=v: return False
            return sum(a[t][-1-t] for t in range(k))==v
        for k in range(min(m,n),0,-1):
            for i in range(m-k+1):
                for j in range(n-k+1):
                    if good(i,j,k): return k
