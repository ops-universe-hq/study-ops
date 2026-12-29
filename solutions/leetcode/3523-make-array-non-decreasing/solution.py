class Solution:
    def maximumPossibleSize(self, nums):
        peak = float('-inf')
        count = 0
        for x in nums:
            if x>=peak:
                peak = x
                count += 1
        return count
