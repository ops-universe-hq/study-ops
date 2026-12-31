class Solution:
    def firstElement(self, n):
        a,b = 0,1
        mod = 1000000007
        for bit in bin(n)[2:]:
            c,d = a*(2*b-a)%mod,(a*a+b*b)%mod
            a,b = (c,d) if bit=='0' else (d,(c+d)%mod)
        return a
