from collections import defaultdict
from typing import List

class Solution:
    def countBlackBlocks(self, m: int, n: int, coordinates: List[List[int]]) -> List[int]:
        block_counts = defaultdict(int)

        for r, c in coordinates:
            for dr in range(2):
                for dc in range(2):
                    nr = r - dr
                    nc = c - dc
                    if 0 <= nr < m - 1 and 0 <= nc < n - 1:
                        block_counts[(nr, nc)] += 1

        ans = [0] * 5
        total_blocks = (m - 1) * (n - 1)
        count_with_black = 0

        for count in block_counts.values():
            if count > 0:
                ans[count] += 1
                count_with_black += 1

        ans[0] = total_blocks - count_with_black
        return ans
