class Solution:
    def buyMaximumProducts(self, k, prices):
        total = 0
        for price,limit in sorted((x,i) for i,x in enumerate(prices,1)):
            count = min(limit,k//price) if price else limit
            total += count
            k -= count*price
        return total
