class Solution:
    def nonSpecialCount(self, l, r):
        from math import isqrt
        n = isqrt(r)
        prime = [False,False]+[True]*(n-1)
        for i in range(2,isqrt(n)+1):
            if prime[i]:
                for j in range(i*i,n+1,i):
                    prime[j] = False
        return r-l+1-sum(prime[isqrt(l-1)+1:])
