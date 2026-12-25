class Solution:
    def minDistance(self, houses, k):
        from functools import cache
        houses.sort()
        n = len(houses)
        @cache
        def cost(i,j):
            if j<=i:
                return 0
            return houses[j]-houses[i]+cost(i+1,j-1)
        @cache
        def dp(i,t):
            if t==1:
                return cost(i,n-1)
            return min(cost(i,j)+dp(j+1,t-1) for j in range(i,n-t+1))
        return dp(0,k)
