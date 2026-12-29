class Solution:
    def minOperations(self, nums, queries):
        from bisect import bisect_left
        from itertools import accumulate
        nums.sort()
        prefix = list(accumulate(nums,initial=0))
        result = []
        for q in queries:
            i = bisect_left(nums,q)
            result.append(i*q-prefix[i]+prefix[-1]-prefix[i]-(len(nums)-i)*q)
        return result
