class Solution:
    def extremumRatioSum(self, nums):
        total = run = 0
        prev = None
        for x in nums:
            run = run+1 if x==prev else 1
            total += run
            prev = x
        return total
