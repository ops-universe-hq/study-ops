class Solution:
    def minPrice(self, prices, discounts):
        prices.sort(reverse=True)
        discounts.sort(reverse=True)
        savings = sum(p*d for p,d in zip(prices,discounts))
        return (100*sum(prices)-savings)/100
