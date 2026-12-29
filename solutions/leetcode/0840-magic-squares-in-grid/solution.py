class Solution:
    def numMagicSquaresInside(self,grid):
        def good(i,j):
            a=[r[j:j+3] for r in grid[i:i+3]]
            if sorted(sum(a,[]))!=list(range(1,10)): return False
            if a[1][1]!=5: return False
            lines=a+list(zip(*a))
            if not all(sum(r)==15 for r in lines): return False
            return a[0][0]+a[2][2]==10 and a[0][2]+a[2][0]==10
        m,n=len(grid),len(grid[0])
        return sum(good(i,j) for i in range(m-2) for j in range(n-2))
