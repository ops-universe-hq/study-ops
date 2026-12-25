from collections import deque
from typing import List

class Solution:
    def maxMoves(self, kx: int, ky: int, positions: List[List[int]]) -> int:
        n = len(positions)
        all_pos = [[kx, ky]] + positions
        m = n + 1

        # Precompute shortest knight distance between any two points in all_pos
        dist = [[0] * m for _ in range(m)]
        for i in range(m):
            sx, sy = all_pos[i]
            d = [[-1] * 50 for _ in range(50)]
            q = deque([(sx, sy)])
            d[sx][sy] = 0
            while q:
                x, y = q.popleft()
                for dx, dy in [(-2, -1), (-2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2), (2, -1), (2, 1)]:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < 50 and 0 <= ny < 50 and d[nx][ny] == -1:
                        d[nx][ny] = d[x][y] + 1
                        q.append((nx, ny))
            for j in range(m):
                tx, ty = all_pos[j]
                dist[i][j] = d[tx][ty]

        # Memoization for minimax
        # state: (mask, u)
        # mask: bitmask of captured pawns (size n)
        # u: index of the current position of the knight in all_pos (0 to n)
        # turn: Alice (True) or Bob (False)
        # We can determine the turn from the number of set bits in mask.
        # total moves = n, Alice plays at even number of captured pawns (0, 2, ...), Bob at odd.

        memo = {}

        def solve(mask, u):
            if mask == (1 << n) - 1:
                return 0
            state = (mask, u)
            if state in memo:
                return memo[state]

            turn_alice = (bin(mask).count('1') % 2 == 0)

            if turn_alice:
                res = -1
                for i in range(n):
                    if not (mask & (1 << i)):
                        # Alice captures pawn i (which is at index i+1 in all_pos)
                        cost = dist[u][i + 1]
                        res = max(res, cost + solve(mask | (1 << i), i + 1))
                memo[state] = res
                return res
            else:
                res = float('inf')
                for i in range(n):
                    if not (mask & (1 << i)):
                        cost = dist[u][i + 1]
                        res = min(res, cost + solve(mask | (1 << i), i + 1))
                memo[state] = res
                return res

        return solve(0, 0)
