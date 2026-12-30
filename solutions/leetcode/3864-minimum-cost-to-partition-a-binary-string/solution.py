class Solution:
    def minCost(self,s,encCost,flatCost):
        def cost(l,r):
            x=s.count('1',l,r)
            if not x: return flatCost
            v=(r-l)*x*encCost
            if (r-l)%2: return v
            m=(l+r)//2
            return min(v,cost(l,m)+cost(m,r))
        return cost(0,len(s))
