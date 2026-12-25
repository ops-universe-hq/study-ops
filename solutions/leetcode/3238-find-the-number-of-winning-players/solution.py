from typing import List
from collections import defaultdict

class Solution:
    def winningPlayerCount(self, n: int, pick: List[List[int]]) -> int:
        counts = defaultdict(lambda: defaultdict(int))
        for x, y in pick:
            counts[x][y] += 1

        winning_count = 0
        for i in range(n):
            won = False
            for color, count in counts[i].items():
                if count > i:
                    won = True
                    break
            if won:
                winning_count += 1

        return winning_count
