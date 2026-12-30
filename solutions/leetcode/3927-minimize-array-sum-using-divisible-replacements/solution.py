class Solution:
    def minArraySum(self, nums):
        limit = max(nums)
        best = list(range(limit+1))
        for d in sorted(set(nums)):
            if best[d] != d:
                continue
            for x in range(2*d,limit+1,d):
                if best[x] == x:
                    best[x] = d
        return sum(best[x] for x in nums)
