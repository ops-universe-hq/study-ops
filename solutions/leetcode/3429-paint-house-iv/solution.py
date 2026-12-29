class Solution:
    def minCost(self, n, cost):
        dp = {(-1,-1):0}
        for i in range(n//2):
            nxt = {}
            for a in range(3):
                for b in range(3):
                    if a!=b:
                        nxt[a,b] = cost[i][a]+cost[-1-i][b]+min(v for (x,y),v in dp.items() if x!=a and y!=b)
            dp = nxt
        return min(dp.values())
