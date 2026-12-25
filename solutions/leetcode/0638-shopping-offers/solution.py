class Solution:
    def shoppingOffers(self,price,special,needs):
        from functools import cache
        def direct(p):
            return sum(a*b for a,b in zip(p,price))
        offers=[s for s in special if s[-1]<direct(s)]
        @cache
        def cost(p):
            best=direct(p)
            for s in offers:
                rem=tuple(a-b for a,b in zip(p,s))
                if min(rem)>=0: best=min(best,s[-1]+cost(rem))
            return best
        return cost(tuple(needs))
