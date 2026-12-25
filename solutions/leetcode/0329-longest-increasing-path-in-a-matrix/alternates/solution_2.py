from collections import deque
class Solution:
    def longestIncreasingPath(self, matrix: list[list[int]]) -> int:
        m, n = len(matrix), len(matrix[0])
        out = [[0]*n for _ in range(m)]
        q = deque()
        for r in range(m):
            for c in range(n):
                out[r][c] = sum(0 <= r+dr < m and 0 <= c+dc < n and matrix[r+dr][c+dc] > matrix[r][c] for dr,dc in ((1,0),(-1,0),(0,1),(0,-1)))
                if out[r][c] == 0: q.append((r,c))
        length = 0
        while q:
            length += 1
            for _ in range(len(q)):
                r,c=q.popleft()
                for dr,dc in ((1,0),(-1,0),(0,1),(0,-1)):
                    nr,nc=r+dr,c+dc
                    if 0<=nr<m and 0<=nc<n and matrix[nr][nc] < matrix[r][c]:
                        out[nr][nc] -= 1
                        if out[nr][nc] == 0: q.append((nr,nc))
        return length
