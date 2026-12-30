class Solution:
    def maximumSaleItems(self, items, budget):
        dp = [0]*(budget+1)
        for f,p in items:
            gain = sum(g%f == 0 for g,_ in items)
            for b in range(budget,p-1,-1):
                dp[b] = max(dp[b],dp[b-p]+gain)
        cheap = min(p for _,p in items)
        return max(v+(budget-b)//cheap for b,v in enumerate(dp))
