class Solution:
    def minFlips(self,s):
        n=len(s)
        bad=0
        best=n
        for i,c in enumerate(s+s):
            bad+=int(c)!=(i%2)
            if i>=n: bad-=int(s[i-n])!=((i-n)%2)
            if i>=n-1: best=min(best,bad,n-bad)
        return best
