class Solution:
    def maxSubarrays(self, nums):
        mask = -1
        count = 0
        for x in nums:
            mask &= x
            if not mask:
                count += 1
                mask = -1
        return max(1,count)
