class Solution:
    def minimumCost(self, cost1, cost2, costBoth, need1, need2):
        return min(n*costBoth+max(0,need1-n)*cost1+max(0,need2-n)*cost2 for n in (0,need1,need2))
