from typing import List

class Solution:
    def maxIncreasingGroups(self, usageLimits: List[int]) -> int:
        usageLimits.sort()
        groups = 0
        total_elements = 0
        for limit in usageLimits:
            total_elements += limit
            if total_elements >= (groups + 1) * (groups + 2) // 2:
                groups += 1
        return groups
