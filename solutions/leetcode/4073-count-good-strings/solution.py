class Solution:
    def countGoodStrings(self,n):
        mod=10**9+7
        def fib(x):
            if not x: return 0,1
            a,b=fib(x//2)
            c=a*(2*b-a)%mod
            d=(a*a+b*b)%mod
            if x%2: return d,(c+d)%mod
            return c,d
        return 2*fib(n)[0]%mod
