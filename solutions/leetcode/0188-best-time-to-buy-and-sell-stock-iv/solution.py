class Solution:
    def maxProfit(self, k: int, prices: list[int]) -> int:
        if not prices or k == 0: return 0
        if k >= len(prices) // 2: return sum(max(0, b-a) for a,b in zip(prices, prices[1:]))
        buy = [-10**18] * k
        sell = [0] * k
        for p in prices:
            buy[0] = max(buy[0], -p)
            sell[0] = max(sell[0], buy[0] + p)
            for i in range(1, k):
                buy[i] = max(buy[i], sell[i-1] - p)
                sell[i] = max(sell[i], buy[i] + p)
        return sell[-1]
