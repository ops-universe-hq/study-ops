class Solution:
    def maximumScore(self, nums):
        total = sum(nums)
        best = float('-inf')
        low = float('inf')
        for x in nums[:0:-1]:
            total -= x
            low = min(low,x)
            best = max(best,total-low)
        return best
