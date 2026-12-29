class Solution:
    def minScoreTriangulation(self,values):
        from functools import cache
        @cache
        def cost(i,j):
            if j<=i+1: return 0
            p=values[i]*values[j]
            return min(cost(i,k)+cost(k,j)+p*values[k] for k in range(i+1,j))
        return cost(0,len(values)-1)
