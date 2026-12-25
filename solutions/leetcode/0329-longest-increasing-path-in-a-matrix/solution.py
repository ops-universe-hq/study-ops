from functools import lru_cache
class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        m,n=len(matrix),len(matrix[0])
        @lru_cache(None)
        def f(r,c):
            return 1+max([f(a,b) for a,b in ((r+1,c),(r-1,c),(r,c+1),(r,c-1)) if 0<=a<m and 0<=b<n and matrix[a][b]>matrix[r][c]] or [0])
        return max(f(r,c) for r in range(m) for c in range(n))
