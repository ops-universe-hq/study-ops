class Solution:
    def checkRecord(self, n):
        mod = 10**9+7
        a,b,c,d,e,f = 1,0,0,0,0,0
        for _ in range(n):
            x = (a+b+c)%mod
            a,b,c,d,e,f = x,a,b,(x+d+e+f)%mod,d,e
        return (a+b+c+d+e+f)%mod
