class Solution:
    def maxCapacity(self, costs, capacity, budget):
        from bisect import bisect_left
        prices = []
        best = [0]
        ans = 0
        for cost,value in sorted(zip(costs,capacity)):
            if cost>=budget:
                break
            j = bisect_left(prices,budget-cost)
            ans = max(ans,value+best[j])
            prices.append(cost)
            best.append(max(value,best[-1]))
        return ans
