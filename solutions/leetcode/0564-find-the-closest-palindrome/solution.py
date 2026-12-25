class Solution:
    def nearestPalindromic(self, n):
        k = len(n)
        x = int(n)
        p = int(n[:(k+1)//2])
        cand = {10**(k-1)-1,10**k+1}
        for y in (p-1,p,p+1):
            s = str(y)
            cand.add(int(s+s[::-1][k%2:]))
        cand.discard(x)
        return str(min(cand,key=lambda z:(abs(z-x),z)))
