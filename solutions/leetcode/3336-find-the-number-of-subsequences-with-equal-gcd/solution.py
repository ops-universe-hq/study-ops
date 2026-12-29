class Solution:
    def subsequencePairCount(self, nums):
        from math import gcd
        from collections import Counter
        m = 1000000007
        dp = {(0,0):1}
        for x,c in Counter(nums).items():
            one = pow(2,c,m)-1
            both = (pow(3,c,m)-1-2*one)%m
            nxt = dp.copy()
            for (a,b),v in dp.items():
                i,j = gcd(a,x),gcd(b,x)
                nxt[i,b] = (nxt.get((i,b),0)+v*one)%m
                nxt[a,j] = (nxt.get((a,j),0)+v*one)%m
                nxt[i,j] = (nxt.get((i,j),0)+v*both)%m
            dp = nxt
        return sum(v for (a,b),v in dp.items() if a==b and a)%m
