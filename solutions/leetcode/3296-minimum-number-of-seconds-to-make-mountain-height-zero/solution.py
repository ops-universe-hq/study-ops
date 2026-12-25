import math
from typing import List

class Solution:
    def minNumberOfSeconds(self, mountainHeight: int, workerTimes: List[int]) -> int:
        def can_reduce(time: int) -> bool:
            total_reduced = 0
            for w in workerTimes:
                # w * x * (x + 1) / 2 <= time
                # x * (x + 1) <= 2 * time / w
                max_x = int((math.isqrt(1 + 8 * (time // w)) - 1) // 2)
                total_reduced += max_x
                if total_reduced >= mountainHeight:
                    return True
            return total_reduced >= mountainHeight

        low = 1
        high = max(workerTimes) * mountainHeight * (mountainHeight + 1) // 2
        ans = high

        while low <= high:
            mid = (low + high) // 2
            if can_reduce(mid):
                ans = mid
                high = mid - 1
            else:
                low = mid + 1

        return ans
