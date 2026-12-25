from typing import List

class Solution:
    def canMakeSquare(self, grid: List[List[str]]) -> bool:
        for i in range(2):
            for j in range(2):
                cells = [
                    grid[i][j],
                    grid[i+1][j],
                    grid[i][j+1],
                    grid[i+1][j+1]
                ]
                b_count = cells.count('B')
                w_count = cells.count('W')
                if b_count >= 3 or w_count >= 3:
                    return True
        return False
