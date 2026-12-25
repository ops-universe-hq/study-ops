class Solution:
    def rob(self, nums):
        prev = best = 0
        for amount in nums:
            prev, best = best, max(best, prev + amount)
        return best
