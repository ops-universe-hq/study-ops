class Solution:
    def numDupDigitsAtMostN(self, n):
        from functools import cache
        digits = list(map(int,str(n)))
        @cache
        def dp(i,mask,tight):
            if i==len(digits):
                return int(mask!=0)
            total = 0
            for d in range(1+(digits[i] if tight else 9)):
                if not mask>>d&1:
                    m = mask|1<<d if mask or d else 0
                    total += dp(i+1,m,tight and d==digits[i])
            return total
        return n-dp(0,0,True)
