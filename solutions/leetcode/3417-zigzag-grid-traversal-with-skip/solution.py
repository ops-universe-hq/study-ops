from typing import List

class Solution:
    def zigzagTraversal(self, grid: List[List[int]]) -> List[int]:
        result = []
        m = len(grid)
        n = len(grid[0])
        take = True

        for i in range(m):
            if i % 2 == 0:
                for j in range(n):
                    if take:
                        result.append(grid[i][j])
                    take = not take
            else:
                for j in range(n - 1, -1, -1):
                    if take:
                        result.append(grid[i][j])
                    take = not take

        return result
