from typing import List

class Solution:
    def sumDistance(self, nums: List[int], s: str, d: int) -> int:
        MOD = 10**9 + 7
        n = len(nums)
        final_pos = []
        for i in range(n):
            if s[i] == 'R':
                final_pos.append(nums[i] + d)
            else:
                final_pos.append(nums[i] - d)

        final_pos.sort()

        total_sum = 0
        prefix_sum = 0
        for i in range(n):
            total_sum = (total_sum + i * final_pos[i] - prefix_sum) % MOD
            prefix_sum = (prefix_sum + final_pos[i]) % MOD

        return total_sum
