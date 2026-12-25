class Solution:
    def minMaxCandy(self, prices, k):
        n = len(prices)
        prices.sort()

        # Minimum cost
        min_cost = 0
        buy = 0
        free = n - 1
        while buy <= free:
            min_cost += prices[buy]
            buy += 1
            free -= k

        # Maximum cost
        max_cost = 0
        buy = n - 1
        free = 0
        while buy >= free:
            max_cost += prices[buy]
            buy -= 1
            free += k

        return [min_cost, max_cost]
