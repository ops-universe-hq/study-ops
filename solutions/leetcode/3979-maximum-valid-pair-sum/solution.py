class Solution:
    def maxValidPairSum(self, nums: list[int], k: int) -> int:
        max_prev = -float('inf')
        ans = -float('inf')
        for j in range(k, len(nums)):
            max_prev = max(max_prev, nums[j - k])
            ans = max(ans, max_prev + nums[j])
        return ans
