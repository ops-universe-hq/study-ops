class Solution:
    def countGroups(self, mat: list[list[int]]) -> int:
        if not mat or not mat[0]:
            return 0

        n = len(mat)
        m = len(mat[0])
        visited = [[False for _ in range(m)] for _ in range(n)]
        count = 0

        for i in range(n):
            for j in range(m):
                if mat[i][j] == 1 and not visited[i][j]:
                    # Perform BFS or DFS to find the connected component
                    queue = [(i, j)]
                    visited[i][j] = True
                    is_surrounded = True

                    head = 0
                    while head < len(queue):
                        r, c = queue[head]
                        head += 1

                        # Check if any cell is on the boundary
                        if r == 0 or r == n - 1 or c == 0 or c == m - 1:
                            is_surrounded = False

                        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                            nr, nc = r + dr, c + dc
                            if 0 <= nr < n and 0 <= nc < m:
                                if mat[nr][nc] == 1 and not visited[nr][nc]:
                                    visited[nr][nc] = True
                                    queue.append((nr, nc))

                    if is_surrounded:
                        count += 1

        return count
