class Solution:
    def findPaths(self,m,n,maxMove,startRow,startColumn):
        from functools import cache
        @cache
        def f(i,j,k):
            if not (0<=i<m and 0<=j<n): return 1
            if not k: return 0
            k-=1
            return (f(i+1,j,k)+f(i-1,j,k)+f(i,j+1,k)+f(i,j-1,k))%1000000007
        return f(startRow,startColumn,maxMove)
