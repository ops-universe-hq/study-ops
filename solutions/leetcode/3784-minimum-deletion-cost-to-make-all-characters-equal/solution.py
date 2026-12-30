class Solution:
    def minCost(self, s, cost):
        from collections import Counter
        totals = Counter()
        for c,x in zip(s,cost):
            totals[c] += x
        return sum(cost)-max(totals.values())
