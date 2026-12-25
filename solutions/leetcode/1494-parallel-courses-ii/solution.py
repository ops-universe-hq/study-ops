class Solution:
    def minNumberOfSemesters(self, n, relations, k):
        from itertools import combinations
        from functools import cache
        req = [0]*n
        for u,v in relations:
            req[v-1] |= 1<<(u-1)
        @cache
        def dp(mask):
            if not mask:
                return 0
            free = [1<<i for i in range(n) if mask>>i&1 and not mask&req[i]]
            if len(free)<=k:
                return 1+dp(mask^sum(free))
            return 1+min(dp(mask^sum(c)) for c in combinations(free,k))
        return dp((1<<n)-1)
