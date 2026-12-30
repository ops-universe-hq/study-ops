class Solution:
    def minimumCost(self, s, t, flipCost, swapCost, crossCost):
        a = sum(x<y for x,y in zip(s,t))
        b = sum(x>y for x,y in zip(s,t))
        pairs = min(a,b)
        rest = abs(a-b)
        cost = pairs*min(2*flipCost,swapCost)
        cost += rest//2*min(2*flipCost,swapCost+crossCost)
        return cost+rest%2*flipCost
