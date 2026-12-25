class Solution:
    def atMostNGivenDigitSet(self, digits, n):
        s = str(n)
        m = len(digits)
        ans = sum(m**i for i in range(1,len(s)))
        for i,c in enumerate(s):
            ans += sum(d<c for d in digits)*m**(len(s)-i-1)
            if c not in digits:
                return ans
        return ans+1
