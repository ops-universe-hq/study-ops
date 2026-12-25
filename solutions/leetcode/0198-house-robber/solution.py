class Solution:
    def rob(self, nums):
        skip=take=0
        for value in nums:
            skip,take=max(skip,take),skip+value
        return max(skip,take)
