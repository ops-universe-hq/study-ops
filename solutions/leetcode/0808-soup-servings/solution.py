class Solution:
    def soupServings(self,n):
        from functools import cache
        if n>5000: return 1.0
        @cache
        def f(a,b):
            if a<=0: return 0.5 if b<=0 else 1.0
            if b<=0: return 0.0
            return sum(f(a-i,b-4+i) for i in range(1,5))/4
        m=(n+24)//25
        return f(m,m)
