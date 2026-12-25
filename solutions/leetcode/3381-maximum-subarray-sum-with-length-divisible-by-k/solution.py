from typing import List
import math

class Solution:
    def maxSubarraySum(self, nums: List[int], k: int) -> int:
        n = len(nums)
        prefix = [0] * (n + 1)
        for i in range(n):
            prefix[i + 1] = prefix[i] + nums[i]

        min_prefix = [math.inf] * k
        ans = -math.inf

        for i in range(n + 1):
            rem = i % k
            if min_prefix[rem] != math.inf:
                ans = max(ans, prefix[i] - min_prefix[rem])
            if prefix[i] < min_prefix[rem]:
                min_prefix[rem] = prefix[i]

        return ans
