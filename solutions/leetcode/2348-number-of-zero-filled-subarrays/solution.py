class Solution:
    def zeroFilledSubarray(self, nums):
        total = run = 0
        for x in nums:
            run = 0 if x else run+1
            total += run
        return total
