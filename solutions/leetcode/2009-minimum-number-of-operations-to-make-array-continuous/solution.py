class Solution:
    def minOperations(self, nums):
        n = len(nums)
        a = sorted(set(nums))
        i = best = 0
        for j,x in enumerate(a):
            while x-a[i]>=n:
                i += 1
            best = max(best,j-i+1)
        return n-best
