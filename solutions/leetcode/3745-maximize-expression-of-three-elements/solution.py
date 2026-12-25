from typing import List

class Solution:
    def maximizeExpressionOfThree(self, nums: List[int]) -> int:
        nums.sort()
        # To maximize a + b - c, we want a and b to be as large as possible,
        # and c to be as small as possible.
        # Since we need three distinct elements from nums, and nums length >= 3:
        # The largest two elements will be nums[-1] and nums[-2].
        # The smallest element will be nums[0].
        # Thus, a = nums[-1], b = nums[-2], c = nums[0] (or any combination of top 2 and smallest).
        return nums[-1] + nums[-2] - nums[0]
