class Solution:
    def countSubarrays(self, nums, minK, maxK):
        total = run = 0
        for x in nums:
            run = run+1 if minK <= x <= maxK else 0
            total += run
        return total
