class Solution:
    def connectTwoGroups(self, cost):
        from functools import cache
        cheapest = list(map(min,zip(*cost)))
        @cache
        def dp(i,mask):
            if i==len(cost):
                return sum(v for j,v in enumerate(cheapest) if not mask>>j&1)
            return min(v+dp(i+1,mask|1<<j) for j,v in enumerate(cost[i]))
        return dp(0,0)
