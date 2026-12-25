from collections import deque

class Solution:
    def maximumMinutes(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])

        # Calculate fire arrival time for each cell
        fire_time = [[float('inf')] * n for _ in range(m)]
        fire_q = deque()
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 1:
                    fire_q.append((r, c))
                    fire_time[r][c] = 0

        while fire_q:
            r, c = fire_q.popleft()
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 0:
                    if fire_time[r][c] + 1 < fire_time[nr][nc]:
                        fire_time[nr][nc] = fire_time[r][c] + 1
                        fire_q.append((nr, nc))

        # Helper function to check if we can reach the safehouse with a given wait time
        def can_reach(wait_time: int) -> bool:
            if fire_time[0][0] <= wait_time:
                return False

            person_time = [[float('inf')] * n for _ in range(m)]
            person_q = deque([(0, 0)])
            person_time[0][0] = wait_time

            while person_q:
                r, c = person_q.popleft()
                t = person_time[r][c]

                if r == m - 1 and c == n - 1:
                    return True

                for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 0:
                        nt = t + 1
                        # If we reach the safehouse exactly when the fire does, it's allowed
                        if nr == m - 1 and nc == n - 1:
                            if nt <= fire_time[nr][nc]:
                                return True
                        # For other cells, we must arrive strictly before the fire
                        if nt < fire_time[nr][nc] and nt < person_time[nr][nc]:
                            person_time[nr][nc] = nt
                            person_q.append((nr, nc))
            return False

        # If we cannot reach even with 0 wait time
        if not can_reach(0):
            return -1

        # If fire never reaches the safehouse (or we can stay indefinitely large)
        # Max possible shortest path is m * n, so max wait time is around 200000
        # Let's check a sufficiently large number, e.g., 10**9
        if can_reach(10**9):
            return 10**9

        # Binary search for the maximum wait time
        low, high = 0, m * n
        ans = 0
        while low <= high:
            mid = (low + high) // 2
            if can_reach(mid):
                ans = mid
                low = mid + 1
            else:
                high = mid - 1

        return ans
