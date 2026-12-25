class Solution:
    def minimumIncompatibility(self, nums, k):
        from functools import cache
        from itertools import combinations
        from collections import Counter
        if max(Counter(nums).values())>k:
            return -1
        nums.sort()
        n = len(nums)
        size = n//k
        @cache
        def dp(mask):
            if not mask:
                return 0
            ids = {}
            for i,v in enumerate(nums):
                if mask>>i&1:
                    ids.setdefault(v,i)
            if len(ids)<size:
                return 10000
            a,*rest = ids.values()
            best = 10000
            for group in combinations(rest,size-1):
                g = (a,)+group
                part = sum(1<<i for i in g)
                best = min(best,nums[g[-1]]-nums[a]+dp(mask^part))
            return best
        return dp((1<<n)-1)
