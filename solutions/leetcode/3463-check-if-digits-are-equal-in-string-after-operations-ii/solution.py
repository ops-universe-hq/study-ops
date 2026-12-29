class Solution:
    def hasSameDigits(self, s):
        from math import comb
        n = len(s)-2
        for p in (2,5):
            total = 0
            for i in range(n+1):
                a,b = n,i
                c = 1
                while b and c:
                    c = c*comb(a%p,b%p)%p
                    a //= p
                    b //= p
                total += c*(ord(s[i])-ord(s[i+1]))
            if total%p:
                return False
        return True
