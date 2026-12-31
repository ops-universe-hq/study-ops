class Solution:
    def countPalindromicPaths(self, matrix):
        from functools import lru_cache
        n,m = len(matrix),len(matrix[0])
        @lru_cache(None)
        def f(i,j,x):
            y = n+m-2-i-j-x
            if i>x or j>y or x>=n or y>=m or matrix[i][j]!=matrix[x][y]:
                return 0
            if x-i+y-j<=1:
                return 1
            return (f(i+1,j,x)+f(i+1,j,x-1)+f(i,j+1,x)+f(i,j+1,x-1))%1000000007
        return f(0,0,n-1)
