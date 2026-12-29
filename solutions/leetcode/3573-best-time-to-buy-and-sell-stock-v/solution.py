class Solution:
    def maximumProfit(self, prices, k):
        cash = [0]*(k+1)
        long = [float('-inf')]*(k+1)
        short = long[:]
        for p in prices:
            for i in range(k,0,-1):
                cash[i] = max(cash[i],long[i]+p,short[i]-p)
                long[i] = max(long[i],cash[i-1]-p)
                short[i] = max(short[i],cash[i-1]+p)
        return cash[k]
