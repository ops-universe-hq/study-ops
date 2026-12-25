class Solution:
    def minCost(self, houses, cost, m, n, target):
        from functools import cache
        @cache
        def dp(i,prev,t):
            if t<0 or t>m-i:
                return float('inf')
            if i==m:
                return 0
            if houses[i]:
                c = houses[i]
                return dp(i+1,c,t-(prev!=c))
            return min(v+dp(i+1,c,t-(prev!=c)) for c,v in enumerate(cost[i],1))
        ans = dp(0,0,target)
        return -1 if ans==float('inf') else ans
