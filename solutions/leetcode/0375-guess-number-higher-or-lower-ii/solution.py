class Solution:
    def getMoneyAmount(self,n):
        from functools import cache
        @cache
        def cost(l,r):
            if l>=r: return 0
            return min(i+max(cost(l,i-1),cost(i+1,r)) for i in range(l,r))
        return cost(1,n)
