from typing import List

class Solution:
    def minimumAddedCoins(self, coins: List[int], target: int) -> int:
        coins.sort()
        added = 0
        current_max = 0
        i = 0
        n = len(coins)

        while current_max < target:
            if i < n and coins[i] <= current_max + 1:
                current_max += coins[i]
                i += 1
            else:
                # We need to add a coin of value current_max + 1
                current_max += current_max + 1
                added += 1

        return added
