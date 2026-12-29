class Solution:
    def sumFourDivisors(self,nums):
        from math import isqrt
        def total(x):
            factors=set()
            for i in range(1,isqrt(x)+1):
                if x%i==0:
                    factors.update((i,x//i))
                    if len(factors)>4: return 0
            return sum(factors) if len(factors)==4 else 0
        return sum(map(total,nums))
